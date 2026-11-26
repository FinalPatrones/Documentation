# 27-oct-2026 · Convención de documentación OpenAPI y publicación solo por la IP

Decisión de arquitectura (Mateo). Regla en `repositorios/CLAUDE.md` §10. Ramas: ms01 `feat/ms01/registro/datos-broker-y-verificacion`, inf04 `feat/inf04/inf01/documentacion-por-ip`, inf05 `feat/inf05/nginx/documentacion-por-ip`. Todas sin commit.

## Qué se decidió

1. **Cada ms# con API HTTP genera su OpenAPI desde el código:** spec en `/docs/openapi.json` y Swagger UI en `/docs/`. Herramienta por lenguaje en §10; referencia: ms01 con springdoc 3.1.1.
2. **inf01 la publica como `/msNN/docs/`** (con `X-Forwarded-Prefix: /msNN`) y un índice en `/docs/`. Solo se reenvía `/docs/` de cada servicio, nunca `/interno/*`.
3. **Solo por la IP pública** (`http://51.161.102.40/docs/`), **nunca por el dominio** (`accionesud.online`): inf05 escribe un server aparte para la IP y el del dominio no incluye el snippet.
4. **Interruptor `DOCS_OCULTAR_EN_IP`** en Infisical `prod` `/compartidos`:
   - `true` la oculta también por la IP;
   - `false` o ausente la muestra.

   Creado el 27 oct con `false`.

## Notas

- Como todo `/compartidos`, `secretos_servicios` copia la variable a cada `msNN.env`. Los servicios no la usan: solo la lee el rol `nginx`.
- Con TLS activo, el server de la IP redirige `/api` al dominio. "Try it out" no funciona desde la IP: la UI es de consulta. Para ejecutar, usar Postman o la UI en local.
- `docs/despliegue/infisical-valores.sh` tenía `DOMINIO_PUBLICO=51.161.102.40`. Volver a correrlo habría devuelto el dominio a la IP y apagado el TLS. Se cambió a `accionesud.online`, el valor vigente en Infisical.

## Verificación

Detalle en los apuntes de cada repositorio.
- **ms01:** 90 pruebas; Postman 34/37 sin fallos.
- **inf04:** `make calidad` sin errores; gateway 22 aserciones con 1 fallo ajeno (frontend no levantado).
- **inf05:** ok=33 y ansible-lint *production*.
- **Plantilla renderizada + snippets** en TLS, HTTP y oculto:
  - `nginx -t` correcto;
  - por la IP, la documentación responde 200;
  - por el dominio, nunca;
  - `/ms01/interno/…` no llega a ms01.
