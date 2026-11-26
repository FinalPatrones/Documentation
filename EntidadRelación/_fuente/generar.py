"""Genera los diagramas (Graphviz → PNG y SVG) y los .md de docs/EntidadRelación.

Uso: python3 generar.py   (requiere `dot` de Graphviz)
"""
import html
import os
import re
import subprocess

from modelo import SERVICIOS

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FLAGS = {"PK", "FK", "UK", "LR", "N"}

COLOR = {
    "pg": "#336791", "pg_cat": "#6b8fb5", "pg_msg": "#7a7a7a",
    "mongo": "#3f8f3a", "mongo_emb": "#e3f1df",
    "es": "#00807a", "es_emb": "#d9f0ee",
    "mem": "#6a4c93", "mem_emb": "#ece6f5",
    "redis": "#c0392b",
}


def e(texto):
    return html.escape(str(texto), quote=True)


def partir(flags):
    marcas = [f.strip() for f in flags.split(",") if f.strip()]
    banderas = [m for m in marcas if m in FLAGS]
    comentario = ", ".join(m for m in marcas if m not in FLAGS)
    return banderas, comentario


def es_catalogo(cols):
    return [c[0] for c in cols][:2] == ["codigo", "descripcion"]


# --------------------------------------------------------------------------
# Graphviz
# --------------------------------------------------------------------------

def nodo_tabla(nombre, cols):
    if nombre in ("outbox", "inbox"):
        color = COLOR["pg_msg"]
    elif es_catalogo(cols):
        color = COLOR["pg_cat"]
    else:
        color = COLOR["pg"]
    filas = [f'<TR><TD COLSPAN="3" BGCOLOR="{color}"><FONT COLOR="white"><B>{e(nombre)}</B></FONT></TD></TR>']
    for col, tipo, flags in cols:
        banderas, coment = partir(flags)
        llave = " ".join(b for b in banderas if b in ("PK", "FK", "UK"))
        if "LR" in banderas:
            llave = (llave + " ↗").strip()
        nombre_col = f"<B>{e(col)}</B>" if "PK" in banderas else e(col)
        if "FK" in banderas:
            nombre_col = f"<I>{nombre_col}</I>"
        tipo_txt = e(tipo) + ("?" if "N" in banderas else "")
        if coment:
            tipo_txt += f' <FONT COLOR="#888888">{e(coment)}</FONT>'
        llave_txt = f'<FONT POINT-SIZE="9" COLOR="#555555">{e(llave)}</FONT>' if llave else " "
        filas.append(
            f'<TR><TD ALIGN="LEFT">{llave_txt}</TD>'
            f'<TD ALIGN="LEFT">{nombre_col}</TD><TD ALIGN="LEFT"><FONT COLOR="#444444">{tipo_txt}</FONT></TD></TR>'
        )
    return '<<TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="3">' + "".join(filas) + "</TABLE>>"


def filas_doc(campos, nivel, emb):
    filas = []
    for campo in campos:
        nombre, tipo, coment = campo[0], campo[1], campo[2]
        hijos = campo[3] if len(campo) > 3 else None
        sangria = "&#160;&#160;&#160;" * nivel + ("└ " if nivel else "")
        fondo = f' BGCOLOR="{emb}"' if nivel else ""
        coment_txt = f' <FONT COLOR="#888888">{e(coment)}</FONT>' if coment else ""
        filas.append(
            f'<TR><TD ALIGN="LEFT"{fondo}>{sangria}{e(nombre)}</TD>'
            f'<TD ALIGN="LEFT"{fondo}><FONT COLOR="#444444">{e(tipo)}</FONT>{coment_txt}</TD></TR>'
        )
        if hijos:
            filas += filas_doc(hijos, nivel + 1, emb)
    return filas


def nodo_doc(nombre, campos, indices, clase):
    color, emb = COLOR[clase], COLOR[clase + "_emb"]
    etiqueta = {"mongo": "colección", "es": "índice", "mem": "estructura en memoria"}[clase]
    filas = [f'<TR><TD COLSPAN="2" BGCOLOR="{color}"><FONT COLOR="white"><B>{e(nombre)}</B>  <FONT POINT-SIZE="9">({etiqueta})</FONT></FONT></TD></TR>']
    filas += filas_doc(campos, 0, emb)
    for ix in indices:
        filas.append(f'<TR><TD COLSPAN="2" ALIGN="LEFT"><FONT POINT-SIZE="9" COLOR="#666666">índice: {e(ix)}</FONT></TD></TR>')
    return '<<TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="3">' + "".join(filas) + "</TABLE>>"


def nodo_redis(db, nombre, claves):
    filas = [f'<TR><TD COLSPAN="3" BGCOLOR="{COLOR["redis"]}"><FONT COLOR="white"><B>{e(db)} · {e(nombre)}</B></FONT></TD></TR>',
             '<TR><TD ALIGN="LEFT"><B>clave</B></TD><TD ALIGN="LEFT"><B>tipo</B></TD><TD ALIGN="LEFT"><B>TTL</B></TD></TR>']
    for clave, tipo, ttl, _ in claves:
        filas.append(f'<TR><TD ALIGN="LEFT">{e(clave)}</TD><TD ALIGN="LEFT">{e(tipo)}</TD><TD ALIGN="LEFT">{e(ttl)}</TD></TR>')
    return '<<TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="3">' + "".join(filas) + "</TABLE>>"


def ident(nombre):
    return "n_" + re.sub(r"[^0-9a-zA-Z_]", "_", nombre)


def clase_doc(s):
    return {"mongo": "mongo", "es": "es", "mixto": "es", "redis": "mem"}.get(s.get("tipo"), "mongo")


def dot_servicio(s):
    titulo = f'{s["id"]} · {s["nombre"]} — {s["almacenes"]}'.replace("`", "")
    out = [
        "digraph G {",
        '  graph [rankdir=LR, fontname="Helvetica", fontsize=16, labelloc=t, nodesep=0.35, ranksep=0.9, pad=0.3,'
        f' label="{e(titulo)}"];',
        '  node [shape=plain, fontname="Helvetica", fontsize=10];',
        '  edge [fontname="Helvetica", fontsize=9, color="#555555", dir=both];',
    ]
    tablas = s["tablas"]
    mensajeria = [t for t in tablas if t[0] in ("outbox", "inbox")]
    for nombre, _, cols in tablas:
        if nombre not in ("outbox", "inbox"):
            out.append(f"  {ident(nombre)} [label={nodo_tabla(nombre, cols)}];")
    if mensajeria:
        out.append('  subgraph cluster_msg { label="mensajería (sin relaciones)"; style=dashed; color="#aaaaaa"; fontsize=10;')
        for nombre, _, cols in mensajeria:
            out.append(f"    {ident(nombre)} [label={nodo_tabla(nombre, cols)}];")
        out.append("  }")
    for padre, hijo, tipo, etq in s["relaciones"]:
        cola, cabeza = {"1N": ("crowodot", "teetee"), "0N": ("crowodot", "teeodot"), "11": ("teeodot", "teetee")}[tipo]
        lbl = f', label="{e(etq)}"' if etq else ""
        out.append(f"  {ident(hijo)} -> {ident(padre)} [arrowtail={cola}, arrowhead={cabeza}{lbl}];")
    if s["colecciones"]:
        clase = clase_doc(s)
        etq = {"mongo": f'db03 · {s["base"]} (MongoDB)', "es": "db06 · Elasticsearch", "mem": "memoria del proceso (por instancia)"}[clase]
        out.append(f'  subgraph cluster_doc {{ label="{e(etq)}"; style=rounded; color="{COLOR[clase]}"; fontsize=11;')
        for nombre, _, campos, indices in s["colecciones"]:
            out.append(f"    {ident(nombre)} [label={nodo_doc(nombre, campos, indices, clase)}];")
        out.append("  }")
        for origen, destino, etq in s["refs_doc"]:
            out.append(f'  {ident(origen)} -> {ident(destino)} [style=dashed, dir=forward, arrowhead=vee, color="{COLOR[clase]}", label="{e(etq)}"];')
    for db, nombre, claves in s["redis"]:
        out.append(f"  {ident(db)} [label={nodo_redis(db, nombre, claves)}];")
    for origen, db, etq in s["redis_refs"]:
        out.append(f'  {ident(origen)} -> {ident(db)} [style=dotted, dir=forward, arrowhead=vee, color="{COLOR["redis"]}", label="{e(etq)}"];')
    out.append("}")
    return "\n".join(out)


# --------------------------------------------------------------------------
# Markdown
# --------------------------------------------------------------------------

def tipo_mermaid(tipo):
    tipo = tipo.replace(" ", "_")
    return re.sub(r"\([^)]*,[^)]*\)", "", tipo)


def mermaid(s):
    lineas = ["erDiagram"]
    for padre, hijo, tipo, etq in s["relaciones"]:
        rel = {"1N": "||--o{", "0N": "|o--o{", "11": "||--o|"}[tipo]
        lineas.append(f'    {padre} {rel} {hijo} : "{etq or "tiene"}"')
    for nombre, _, cols in s["tablas"]:
        lineas.append(f"    {nombre} {{")
        for col, tipo, flags in cols:
            banderas, coment = partir(flags)
            llaves = ", ".join(b for b in banderas if b in ("PK", "FK", "UK"))
            notas = []
            if "LR" in banderas:
                notas.append("ref. lógica")
            if "N" in banderas:
                notas.append("nulo")
            if coment:
                notas.append(coment)
            nota = f' "{"; ".join(notas)}"' if notas else ""
            lineas.append(f"        {tipo_mermaid(tipo)} {col}{(' ' + llaves) if llaves else ''}{nota}")
        lineas.append("    }")
    return "\n".join(lineas)


def json_doc(campos, nivel=1):
    pad = "  " * nivel
    lineas = []
    for i, campo in enumerate(campos):
        nombre, tipo, coment = campo[0], campo[1], campo[2]
        hijos = campo[3] if len(campo) > 3 else None
        coma = "," if i < len(campos) - 1 else ""
        nota = f"  // {coment}" if coment else ""
        if hijos and tipo.startswith("Array"):
            lineas.append(f"{pad}{nombre}: [ {{{nota}")
            lineas += json_doc(hijos, nivel + 1)
            lineas.append(f"{pad}}} ]{coma}")
        elif hijos:
            lineas.append(f"{pad}{nombre}: {{{nota}")
            lineas += json_doc(hijos, nivel + 1)
            lineas.append(f"{pad}}}{coma}")
        else:
            lineas.append(f"{pad}{nombre}: <{tipo}>{coma}{nota}")
    return lineas


LEYENDA_REL = """**Cómo leer el diagrama.** Encabezado azul = tabla de dominio · azul claro = catálogo (tabla de códigos, 3FN) · gris = `outbox`/`inbox`. Columna izquierda: `PK`, `FK`, `UK` y `↗` (referencia lógica a otro ms#, sin FK física porque cada servicio tiene su base). Nombre en **negrita** = parte de la PK; en *cursiva* = FK. `tipo?` = admite nulo. Patas de gallo: `||` exactamente uno, `o|` cero o uno, `o{` cero o muchos. Las líneas punteadas rojas van a claves de Redis."""

LEYENDA_DOC = {
    "mongo": "**Diagrama de modelado de datos (MongoDB).** Cada caja verde es una colección; las filas sombreadas son subdocumentos **embebidos** (└). Las flechas discontinuas son **referencias** (se guarda el `_id` del otro documento, no hay join). Las punteadas rojas van a claves de Redis.",
    "es": "**Modelo de documentos (Elasticsearch).** Cada caja verde azulado es un índice (o patrón de índices) con su mapping; filas sombreadas = objetos anidados. Mismo criterio que el diagrama de modelado de MongoDB.",
    "mem": "**Modelo en memoria.** Cajas moradas = estructuras que viven en el proceso de cada instancia (no persisten). Las punteadas rojas son las suscripciones y lecturas a Redis.",
}


def md_servicio(s):
    m = [f'# {s["id"]} · {s["nombre"]} — persistencia', ""]
    m.append(f'**Dominio:** {s["dominio"]} · **Almacenamiento:** {s["almacenes"]}')
    m.append("")
    m.append(f'> Bosquejo del 26 oct 2026 para discusión del equipo de arquitectura. {s["resumen"]}')
    m.append("")
    m.append("![Diagrama](diagrama.svg)")
    m.append("")
    m.append("También en PNG: [diagrama.png](diagrama.png) (solo en el repo).")
    m.append("")
    if s["tablas"]:
        m.append(LEYENDA_REL)
        m.append("")
    if s["colecciones"]:
        m.append(LEYENDA_DOC[clase_doc(s)])
        m.append("")
    if s["tablas"]:
        m.append(f'## Tablas de `{s["base"]}` (db01)')
        m.append("")
        m.append("| Tabla | Para qué |")
        m.append("|---|---|")
        for nombre, desc, _ in s["tablas"]:
            m.append(f"| `{nombre}` | {desc} |")
        m.append("")
    if s["colecciones"]:
        titulo = {"mongo": f'## Colecciones de `{s["base"]}` (db03)', "es": "## Índices en db06 (Elasticsearch)",
                  "mem": "## Estado en memoria"}[clase_doc(s)]
        m.append(titulo)
        m.append("")
        for nombre, desc, campos, indices in s["colecciones"]:
            m.append(f"### `{nombre}`")
            m.append("")
            m.append(desc)
            m.append("")
            m.append("```js")
            m.append("{")
            m += json_doc(campos)
            m.append("}")
            m.append("```")
            if indices:
                m.append("")
                m.append("Índices: " + " · ".join(f"`{i}`" for i in indices))
            m.append("")
    if s["redis"]:
        m.append("## Claves en Redis")
        m.append("")
        m.append("| Almacén | Clave | Tipo | TTL | Contenido |")
        m.append("|---|---|---|---|---|")
        for db, nombre, claves in s["redis"]:
            for clave, tipo, ttl, desc in claves:
                m.append(f"| {db} {nombre} | `{clave}` | {tipo} | {ttl} | {desc} |")
        m.append("")
    if s["notas"]:
        m.append("## Notas de diseño")
        m.append("")
        for n in s["notas"]:
            m.append(f"- {n}")
        m.append("")
    if s["ram"]:
        m.append("Consumo de RAM: ver [ram.md](ram.md).")
        m.append("")
    if s["tablas"]:
        m.append("## Fuente Mermaid")
        m.append("")
        m.append("Mismo modelo relacional en Mermaid (se ve en GitHub, VS Code u Obsidian):")
        m.append("")
        m.append("```mermaid")
        m.append(mermaid(s))
        m.append("```")
        m.append("")
    return "\n".join(m)


def miles(n):
    return f"{n:,}".replace(",", ".")


def humano(nbytes):
    if nbytes >= 1024 * 1024:
        return f"{nbytes / 1024 / 1024:.1f} MB".replace(".", ",")
    if nbytes >= 1024:
        return f"{nbytes / 1024:.0f} KB"
    return f"{nbytes} B"


def md_ram(s):
    r = s["ram"]
    m = [f'# {s["id"]} · {s["nombre"]} — consumo de RAM', ""]
    m.append(f'**Proceso:** {r["proceso"]}')
    m.append("")
    m.append("> Estimaciones de orden de magnitud para dimensionar la VPS; se validan con `INFO memory` / `MEMORY USAGE` de Redis y `docker stats` cuando el servicio esté desplegado.")
    m.append("")
    if r["claves"]:
        m.append("| Clave | Supuesto | Claves / entradas | Bytes c/u (aprox., con overhead) | Total |")
        m.append("|---|---|---|---|---|")
        total = 0
        for clave, supuesto, n, b in r["claves"]:
            total += n * b
            m.append(f"| `{clave}` | {supuesto} | {miles(n)} | {miles(b)} | {humano(n * b)} |")
        m.append(f"| **Total** | | | | **{humano(total)}** |")
        m.append("")
    m.append(r["texto"])
    m.append("")
    return "\n".join(m)


RAM_GLOBAL = """## Presupuesto global de RAM (propuesta)

Límites de contenedor sugeridos para sumar el tamaño de la VPS (patrones-arquitectonicos §10.4). Son topes (`mem_limit`), no consumo típico; los lenguajes siguen siendo el panorama del catálogo, no el stack final.

| Componente | Límite | Configuración clave |
|---|---|---|
| db01 PostgreSQL primario | 1 GB | `shared_buffers=256MB`, `work_mem=4MB`, pool de conexiones por servicio |
| db02 PostgreSQL réplica | 768 MB | `work_mem` mayor solo para ms10 |
| db03 MongoDB | 1 GB | `--wiredTigerCacheSizeGB 0.5` (ms03 + ms08) |
| db04 redis-cache | 320 MB | `maxmemory 256mb`, `allkeys-lru`, `client-output-buffer-limit pubsub 32mb 8mb 60` |
| db05 redis-state | 192 MB | `maxmemory 128mb`, `noeviction`; holgura para el *fork* de la reescritura del AOF |
| db06 Elasticsearch | 2 GB | heap 1 GB (ms09 + ms14) |
| db07 Loki | 512 MB | |
| inf01 Nginx · inf02 RabbitMQ · inf03 Alloy | 64 MB · 512 MB · 128 MB | RabbitMQ `vm_memory_high_watermark` relativo al límite |
| ms01 · ms04 · ms06 (JVM) | 512 MB c/u | `-Xmx384m` |
| ms02 · ms05 · ms12 (Python) | 256 MB c/u | |
| ms09 · ms10 (Python, análisis) | 512 MB c/u | |
| ms11 (Ruby) | 384 MB | |
| ms08 (Node.js) | 256 MB | |
| ms03 · ms14 | 128 MB c/u | |
| ms07 | 128 MB | |
| ms13 | 192 MB | por instancia |
| **Suma de límites** | **≈ 10,9 GB** | → VPS de **12 GB como mínimo, 16 GB recomendado** (sistema operativo y caché de páginas para PostgreSQL y Lucene) |

Uso de Redis por servicio (detalle en cada `ram.md`):

| Almacén | Servicio | Peor caso estimado | De |
|---|---|---|---|
| db04 redis-cache | ms03 (`cot:*`, `hist:*`) | ≈ 15 MB (500 tickers) | 256 MB |
| db04 redis-cache | ms02 (`mercado:*:estado`) | < 2 KB | |
| db04 redis-cache | ms07, ms13 (Pub/Sub) | búferes de salida, ≤ 32 MB por suscriptor | |
| db05 redis-state | ms07 (índice de alertas) | ≈ 1–2 MB (10 000 reglas) | 128 MB |
| db05 redis-state | ms01 (MFA, revocación) | < 1 MB | |
| db05 redis-state | ms02 (lock) | < 1 KB | |

ms04, ms05, ms06, ms11 y ms12 no tienen `ram.md`: solo usan PostgreSQL (cuyo consumo es el de db01/db02) y ms06 apenas **lee** `cot:{ticker}` de db04 sin escribir claves."""


def md_indice():
    m = ["# EntidadRelación — persistencia por microservicio", ""]
    m.append("Bosquejo del modelo de datos de cada ms# (26 oct 2026), derivado de `docs/arquitectura/catalogo-arquitectura.md`. Solo ms01 tiene esquema implementado (`V1__identidad.sql`); el resto es propuesta para revisar en equipo antes de escribir migraciones.")
    m.append("")
    m.append("- Relacional (db01 PostgreSQL, una base por servicio, 3FN): diagrama entidad-relación + fuente Mermaid.")
    m.append("- No relacional (db03 MongoDB): diagrama de modelado de datos de MongoDB (colecciones, embebidos y referencias). Los índices de Elasticsearch (db06) y el estado en memoria de ms13 se dibujan con la misma notación.")
    m.append("- `ram.md`: cómo piensa consumir la RAM el servicio, solo donde aplica (Redis, caché de MongoDB, heap de Elasticsearch o memoria del proceso relevante).")
    m.append("")
    m.append("| ms# | Servicio | Almacenamiento | Diagrama | RAM |")
    m.append("|---|---|---|---|---|")
    for s in SERVICIOS:
        tipo = {"mongo": "Modelado MongoDB", "es": "Documentos (ES)", "mixto": "E-R + documentos (ES)", "redis": "Memoria + Redis"}.get(s.get("tipo"), "Entidad-relación")
        ram = f'[ram.md]({s["carpeta"]}/ram.md)' if s["ram"] else "—"
        m.append(f'| {s["id"]} | [{s["nombre"]}]({s["carpeta"]}/persistencia.md) | {s["almacenes"]} | {tipo} | {ram} |')
    m.append("")
    m.append("## Convenciones comunes")
    m.append("")
    m.append("- Cada base relacional tiene `outbox` si publica eventos e `inbox` si consume (obligatorio en ms04, ms05 y ms06; recomendado en los demás). Mismo esquema de `outbox` que `V1__identidad.sql` de ms01.")
    m.append("- Entre servicios no hay llaves foráneas: se guarda el ID del otro ms# (`↗` en los diagramas) y la consistencia llega por eventos.")
    m.append("- Dinero en `NUMERIC` (nunca `float`), fechas en `TIMESTAMPTZ`, IDs de agregado en `UUID`, catálogos como tablas de códigos.")
    m.append("- Los diagramas se regeneran con `python3 _fuente/generar.py` (requiere Graphviz); el modelo está en `_fuente/modelo.py`.")
    m.append("")
    m.append(RAM_GLOBAL)
    m.append("")
    return "\n".join(m)


def minificar_svg(ruta):
    """Quita comentarios, títulos y espacios del SVG de Graphviz (≈ 20 % menos para subirlo al Drive)."""
    with open(ruta) as f:
        svg = f.read()
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    svg = re.sub(r"<title>.*?</title>", "", svg)
    svg = re.sub(r">\s+<", "><", svg)
    svg = svg.replace('font-family="Helvetica,sans-Serif" ', "")
    svg = svg.replace("<svg ", '<svg font-family="Helvetica,sans-Serif" ', 1)
    with open(ruta, "w") as f:
        f.write(svg)


def main():
    for s in SERVICIOS:
        carpeta = os.path.join(RAIZ, s["carpeta"])
        os.makedirs(carpeta, exist_ok=True)
        dot = dot_servicio(s)
        with open(os.path.join(carpeta, "diagrama.dot"), "w") as f:
            f.write(dot)
        for fmt, extra in (("svg", []), ("png", ["-Gdpi=96"])):
            subprocess.run(["dot", f"-T{fmt}", *extra, "-o", os.path.join(carpeta, f"diagrama.{fmt}")],
                           input=dot.encode(), check=True)
        minificar_svg(os.path.join(carpeta, "diagrama.svg"))
        with open(os.path.join(carpeta, "persistencia.md"), "w") as f:
            f.write(md_servicio(s))
        if s["ram"]:
            with open(os.path.join(carpeta, "ram.md"), "w") as f:
                f.write(md_ram(s))
    with open(os.path.join(RAIZ, "README.md"), "w") as f:
        f.write(md_indice())


if __name__ == "__main__":
    main()
