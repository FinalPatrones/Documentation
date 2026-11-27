# Acciones UD — documentación

Índice de la documentación del proyecto (copia de la carpeta `docs/` del equipo). Se excluyen las propuestas rechazadas, los costos internos, los documentos obsoletos, los respaldos de Jira y los scripts que cargan secretos en Infisical.

En la raíz también están `RequerimientosCasosUso.md` (requerimientos y casos de uso en Markdown) y `patrones-diseno-propuestas.md` (propuesta de patrones de diseño).

```
Documentation/
├── enunciado/
│   ├── instrumento-financiero-2026-3.pdf      ← enunciado oficial del proyecto
│   └── reuniones/                             ← notas de Gemini (resumen + transcripción) y apuntes, por fecha
│       └── preguntas-cliente/                 ← preguntas preparadas para las reuniones con el cliente (13 y 22 oct)
├── requerimientos/
│   ├── RequerimientosCasosUsoDiseño_.pdf      ← OFICIALES (12 oct): RF-01–RF-59, RNF-01–RNF-17, CU-01–CU-36
│   ├── RequerimientosCasosUsoDiseño_2026-10-18.pdf  ← versión del 18 oct (Drive)
│   ├── DoD.pdf                                ← definición de terminado
│   └── backlog.md                             ← HU-01–HU-70 trazadas a RF/CU oficiales
├── planeacion/
│   ├── cronograma.md                          ← cronograma v3 (vigente, cargado en Jira)
│   ├── tablas-sprints.csv                     ← tabla resumen de sprints (hoja "Tablas" del Drive)
│   ├── priorizacion-alcance.md                ← decisiones pedidas al cliente el 13 oct
│   ├── epicas.md · incrementos-resumen.md
│   └── actas/                                 ← actas de reunión (AAAA-MM-DD.md, exportadas del Drive)
├── arquitectura/
│   ├── catalogo-arquitectura.md               ← FUENTE PRINCIPAL (ms#, db#, inf#, ext#, endpoints, eventos)
│   ├── diagrama-dominios.png
│   ├── patrones-arquitectonicos.md
│   ├── contratos-eventos.md                   ← contratos v1 de los eventos (sobre + payload), S2-12
│   ├── catalogo-por-dominio/                  ← el catálogo partido por dominio (md + PDF)
│   ├── diagramas-previos/                     ← nombres antiguos; el catálogo manda sobre ellos
│   └── propuestas/
│       ├── 1-hibrida/                         ← propuesta principal: Arquitectura · Cliente
│       ├── estimacion/                        ← estimación por puntos de función (PDF + xlsx de microservicios)
│       └── apuntes-alternativas-arquitectura.docx
├── EntidadRelación/                          ← persistencia por ms#: E-R (db01), modelado MongoDB (db03), ES y Redis + ram.md (26 oct)
├── frontend/
│   ├── inventario-pantallas.md                ← pantallas UI-* trazadas a HU/RF/CU y endpoints
│   └── mockups.drawio                         ← mockups (Carlos, 21 oct)
├── entregables/
│   ├── acta-constitucion.docx                 ← versión del Drive (20 oct)
│   ├── documento-metricas.pdf                 ← métricas / estimación por casos de uso (Laura, 20 oct)
│   └── manual-aplicacion-v0.pdf
├── apuntes/                                   ← decisiones y correcciones globales, AAAA-MM-DD-tema.md
└── despliegue/                                ← guías de despliegue y validación de fondos en Alpaca
```

**Orden de lectura sugerido:** enunciado → `requerimientos/RequerimientosCasosUsoDiseño_.pdf` → `arquitectura/diagrama-dominios.png` → `arquitectura/catalogo-arquitectura.md` → `planeacion/cronograma.md`.

**Propuestas:** la única propuesta del proyecto es la **híbrida de microservicios** (`arquitectura/propuestas/1-hibrida/`).

**Fuente compartida:** la carpeta de Google Drive "Proyecto Final Patrones". Lo que se sube allá se trae aquí con nombre normalizado (`AAAA-MM-DD`, minúsculas, sin espacios).

## Licencia

Software propietario. © 2026 Daniel Mateo Ballesteros Molina, Carlos Alberto Barriga Gamez, Laura Culma y Alejandro Nuñez. Todos los derechos reservados.

No se permite usar, copiar, modificar, distribuir ni desplegar este código sin autorización escrita de los titulares. El docente y los evaluadores de la Universidad Distrital pueden consultarlo y ejecutarlo para revisarlo y calificarlo. Las dependencias de terceros conservan sus propias licencias. Las condiciones completas están en [`LICENSE`](LICENSE).
