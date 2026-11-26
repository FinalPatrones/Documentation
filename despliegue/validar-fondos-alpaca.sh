#!/usr/bin/env bash
# Valida, SOLO LECTURA, que cada depósito o retiro hecho en Acciones UD (ms06) llegó a
# Alpaca: ms06 movimiento → outbox (FondosDepositados/FondosRetirados) → ms05
# transferencia → Alpaca Broker API (transfer y cash de la cuenta).
#
# Se corre en la VPS (usa los contenedores acciones-ud-db01 y acciones-ud-ms05):
#   ssh ubuntu@51.161.102.40 'bash -s' < docs/despliegue/validar-fondos-alpaca.sh
#   ssh ubuntu@51.161.102.40 'bash -s -- 7' < docs/despliegue/validar-fondos-alpaca.sh   # últimos 7 días
#
# No escribe nada: SELECT en db01 y GET a Alpaca con las credenciales que ya tiene ms05.
set -euo pipefail

DIAS=${1:-30}
[[ "$DIAS" =~ ^[0-9]+$ ]] || { echo "Uso: $0 [días]" >&2; exit 2; }

sql() { docker exec acciones-ud-db01 psql -U postgres -d "$1" -AtX -F ' | ' -c "$2"; }

echo "== 1. ms06 (bd_portafolio): depósitos y retiros de los últimos $DIAS días"
echo "movimiento_id | usuario_id | tipo | monto | ocurrido_en"
sql bd_portafolio "SELECT id, usuario_id, tipo, monto, ocurrido_en FROM movimiento
  WHERE tipo IN ('DEPOSITO', 'RETIRO') AND ocurrido_en > now() - interval '$DIAS days' ORDER BY ocurrido_en"

echo
echo "== 2. ms06: eventos de fondos sin publicar en el outbox (debe ser 0)"
sql bd_portafolio "SELECT count(*) FROM outbox WHERE publicado_en IS NULL
  AND tipo_evento IN ('FondosDepositados', 'FondosRetirados')"

echo
echo "== 3 y 4. ms05 (bd_ejecucion) y Alpaca, movimiento por movimiento"
MOVIMIENTOS=$(sql bd_portafolio "SELECT id FROM movimiento WHERE tipo IN ('DEPOSITO', 'RETIRO')
  AND ocurrido_en > now() - interval '$DIAS days'" | tr '\n' ' ')

docker exec -i -e MOVIMIENTOS="$MOVIMIENTOS" acciones-ud-ms05 python manage.py shell <<'PY'
import os
from ejecucion.broker.fabrica import obtener_broker
from ejecucion.models import CuentaBroker, Transferencia

ids = os.environ['MOVIMIENTOS'].split()
broker = obtener_broker()
consulta = getattr(broker, '_llamar', None)
print('backend del broker:', type(broker).__name__)
transferencias_alpaca = {}


def en_alpaca(cuenta):
    """Transfers de la cuenta en Alpaca, una consulta por cuenta."""
    if consulta is None:
        return None, 'broker falso: no hay Alpaca'
    if cuenta not in transferencias_alpaca:
        r, error = consulta('GET', f'/v1/accounts/{cuenta}/transfers')
        if error or r is None or not r.is_success:
            transferencias_alpaca[cuenta] = (None, f'Alpaca respondió {getattr(r, "status_code", error)}')
        else:
            transferencias_alpaca[cuenta] = ({x['id']: x for x in r.json()}, None)
    return transferencias_alpaca[cuenta]


resumen = {'ok': 0, 'sin_transferencia': 0, 'pendiente': 0, 'rechazada': 0, 'no_en_alpaca': 0}
print('movimiento | dirección | monto | ms05 | intentos | alpaca_transfer_id | Alpaca | último error')
for mov in ids:
    t = Transferencia.objects.filter(movimiento_id=mov).first()
    if t is None:
        resumen['sin_transferencia'] += 1
        print(f'{mov} | - | - | NO LLEGÓ A ms05 (¿evento sin publicar o sin consumir?) | - | - | - | -')
        continue
    cuenta = CuentaBroker.objects.filter(usuario_id=t.usuario_id).first()
    alpaca = '-'
    if t.estado == Transferencia.Estado.ENVIADA and cuenta and cuenta.alpaca_account_id:
        mapa, error = en_alpaca(cuenta.alpaca_account_id)
        if error:
            alpaca = error
        elif t.alpaca_transfer_id in mapa:
            x = mapa[t.alpaca_transfer_id]
            alpaca = f"{x.get('status')} USD {x.get('amount')} ({x.get('direction')})"
            resumen['ok'] += 1
        else:
            alpaca = 'NO EXISTE EN ALPACA'
            resumen['no_en_alpaca'] += 1
    elif t.estado == Transferencia.Estado.RECHAZADA:
        resumen['rechazada'] += 1
    else:
        resumen['pendiente'] += 1
    estado_cuenta = f' (cuenta {cuenta.estado})' if cuenta and cuenta.estado != 'ACTIVA' else ''
    print(f'{mov} | {t.direccion} | {t.monto} | {t.estado}{estado_cuenta} | {t.intentos} | '
          f'{t.alpaca_transfer_id or "-"} | {alpaca} | {(t.ultimo_error or "")[:70]}')

print()
print('== 5. Saldo de cada cuenta en Alpaca frente a lo enviado por ms05')
print('usuario | cuenta Alpaca | estado Alpaca | cash | buying_power | neto enviado por ms05')
for c in CuentaBroker.objects.exclude(alpaca_account_id=None).order_by('creado_en'):
    enviadas = Transferencia.objects.filter(usuario_id=c.usuario_id, estado=Transferencia.Estado.ENVIADA)
    neto = sum((t.monto if t.direccion == 'INCOMING' else -t.monto) for t in enviadas)
    cash = poder = '-'
    if consulta is not None:
        r, error = consulta('GET', f'/v1/trading/accounts/{c.alpaca_account_id}/account')
        if r is not None and r.is_success:
            cuenta_alpaca = r.json()
            cash, poder = cuenta_alpaca.get('cash'), cuenta_alpaca.get('buying_power')
        else:
            cash = f'error {getattr(r, "status_code", error)}'
    print(f'{c.usuario_id} | {c.alpaca_account_id} | {c.estado_alpaca or c.estado} | {cash} | {poder} | {neto}')

print()
print('== Resumen:', ', '.join(f'{k}={v}' for k, v in resumen.items()))
print('ok = la transferencia existe en Alpaca. En el sandbox pasa de QUEUED a COMPLETE en minutos;')
print('el cash de Alpaca también refleja las compras y ventas ya ejecutadas.')
PY
