# ms13 · Gateway tiempo real — persistencia

**Dominio:** Plataforma · **Almacenamiento:** Sin base propia: db04 (Pub/Sub) + db05 (lectura de `jwt:deny:*`) + estado en memoria del proceso

> Bosquejo del 26 oct 2026 para discusión del equipo de arquitectura. No persiste nada: es un servicio de conexiones. Su "modelo de datos" es el estado en memoria de cada instancia (conexiones y suscripciones) y los canales de Redis que escucha.

![Diagrama](diagrama.svg)

También en PNG: [diagrama.png](diagrama.png) (solo en el repo).

**Modelo en memoria.** Cajas moradas = estructuras que viven en el proceso de cada instancia (no persisten). Las punteadas rojas son las suscripciones y lecturas a Redis.

## Estado en memoria

### `conexion (memoria)`

Una por WebSocket abierto en esta instancia.

```js
{
  id: <String>,
  usuario_id: <UUID>,  // del JWT
  jti: <String>,  // para revocación
  expira_en: <Time>,  // exp del JWT
  tickers: <Set<String>>,  // suscritos
  salida: <chan Mensaje>,  // búfer 64
  ultimo_latido: <Time>
}
```

### `indice_ticker (memoria)`

ticker → conexiones suscritas (para reenviar un tick en O(suscriptores)).

```js
{
  ticker: <String>,  // clave
  conexiones: <Set<conexion.id>>
}
```

### `indice_usuario (memoria)`

usuario → conexiones (un usuario puede tener varias pestañas).

```js
{
  usuario_id: <UUID>,  // clave
  conexiones: <Set<conexion.id>>
}
```

## Claves en Redis

| Almacén | Clave | Tipo | TTL | Contenido |
|---|---|---|---|---|
| db04 redis-cache | `ticks.{ticker}` | canal Pub/Sub | — | SUBSCRIBE al primer cliente que mira el ticker; UNSUBSCRIBE al último |
| db04 redis-cache | `usuario.{id}` | canal Pub/Sub | — | reparto entre instancias de eventos por usuario |
| db05 redis-state | `jwt:deny:{jti}` | STRING (lectura) | lo fija ms01 | si existe, se cierra la conexión |

## Notas de diseño

- Los eventos de RabbitMQ (`/soporte`: OrdenEstadoCambiado, SaldoActualizado, AlertaDisparada, UsuarioEstadoCambiado) se reenvían a `usuario.{id}` para que los entregue la instancia que tiene el socket.
- Si la instancia se reinicia, los clientes se reconectan y vuelven a suscribirse: no hay nada que recuperar.

Consumo de RAM: ver [ram.md](ram.md).
