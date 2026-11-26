# 2026-11-02 · ms03 reusa las credenciales Broker de Alpaca para Market Data

## Decisión

ms03 (Datos de Mercado) usa **el mismo cliente OAuth2 de la Broker API sandbox que ms05** para consultar ext02 Alpaca Market Data (opción A). No hace falta abrir una cuenta aparte de la Trading API (opción B).

## Prueba (2 nov, credenciales de Infisical `prod` `/ms05`, sin imprimir valores)

| Llamada | Resultado |
|---|---|
| `POST https://authx.sandbox.alpaca.markets/v1/oauth2/token` (`client_credentials`) | 200 · `Bearer` · `expires_in: 899` |
| `GET https://data.sandbox.alpaca.markets/v2/stocks/snapshots?symbols=AAPL,MSFT` (con y sin `feed=iex`) | 200 · `latestTrade`, `latestQuote`, `dailyBar`, `prevDailyBar` |
| `GET https://data.sandbox.alpaca.markets/v2/stocks/AAPL/bars?timeframe=1Day` | 200 · barras OHLCV |
| Las mismas contra `https://data.alpaca.markets` (producción) | 401: el token del sandbox solo vale en el sandbox |

## Consecuencias para ms03

- Cliente con **caché del token** (dura 15 min): se renueva antes de `expires_in`, no se pide uno por llamada. Es el mismo patrón que ms05.
- Hosts: `authx.sandbox.alpaca.markets` (token) y `data.sandbox.alpaca.markets` (datos). Van como configuración, no fijos en el código, para poder pasar a producción.
- Los datos del sandbox son de prueba: el 2 nov MSFT tenía bid 487,07 / ask 539,88 con cierre en 507. El "último precio" sale de `latestTrade.p`, no del punto medio entre bid y ask, y el spread se muestra tal como llega.
- Sin probar: el WebSocket del sandbox (`stream.data.sandbox.alpaca.markets`) para HU-23 y los límites de llamadas del sandbox.

## Secretos

Es un solo cliente OAuth para dos servicios: si se rotan las credenciales en `/ms05`, `/ms03` debe seguirlas. Por eso conviene que `/ms03` las **referencie** desde `/ms05` (referencias de Infisical) en vez de copiarlas.

ms03 usa **los mismos nombres** que ms05, para que la referencia sea directa:
- `ALPACA_CLIENT_ID` y `ALPACA_CLIENT_SECRET`;
- `ALPACA_AUTH_URL=https://authx.sandbox.alpaca.markets`;
- `ALPACA_DATA_URL=https://data.sandbox.alpaca.markets`.

Al 2 nov la carpeta `/ms03` no existe. El asistente no puede escribir en Infisical.

## Implementación (2 nov)

ms03 ya tenía las cotizaciones en `main` (S3-11, Alejandro), pero solo se autenticaba con las cabeceras `APCA-*` o con Basic. Con estas credenciales ambas dan 401 en `data.sandbox` (probado). La rama `feat/ms03/datos-mercado/cotizacion-cache` agrega OAuth2 con el token en caché y la documentación OpenAPI. Está probada con la imagen Docker, un Redis real y el sandbox. Ver `repositorios/repos/ms03-DatosMercado/docs/apuntes/2026-11-02-oauth2-alpaca-y-openapi.md`.
