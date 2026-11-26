# ms01 · Identidad y Perfil — consumo de RAM

**Proceso:** JVM (Spring Boot). Límite de contenedor sugerido 512 MB con `-Xmx384m`.

> Estimaciones de orden de magnitud para dimensionar la VPS; se validan con `INFO memory` / `MEMORY USAGE` de Redis y `docker stats` cuando el servicio esté desplegado.

| Clave | Supuesto | Claves / entradas | Bytes c/u (aprox., con overhead) | Total |
|---|---|---|---|---|
| `mfa:{userId}` | ≈ 1 500 logins simultáneos en pico (RNF-01) | 1.500 | 220 | 322 KB |
| `mfa:intentos:{userId}` | mismo universo que mfa | 1.500 | 90 | 132 KB |
| `jwt:deny:{jti}` | logouts y revocaciones dentro de la vida del access token (15 min) | 3.000 | 110 | 322 KB |
| **Total** | | | | **776 KB** |

Todas las claves de ms01 en db05 llevan TTL, así que la memoria se recicla sola: el peor caso queda por debajo de 1 MB de los 128 MB de `maxmemory` de db05. Como db05 es `noeviction`, **una clave sin TTL es un error**: si db05 se llenara, los `SET` fallarían y nadie podría iniciar sesión. Por eso el TTL se fija en el mismo comando (`SET … EX` / `HSET` + `EXPIRE` en un `MULTI`).

El access token dura 15 min, así que `jwt:deny:{jti}` nunca vive más que eso. Si en el futuro el access token se alarga, la lista de revocación crece proporcionalmente.

En la JVM no se guarda estado de sesión (servicio sin estado); la única caché en proceso propuesta es la de las llaves JWKS propias (unos KB).
