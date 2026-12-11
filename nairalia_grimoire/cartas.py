"""Baraja de lectura del Grimorio. La edición de archivo lleva también sus fuentes."""

from html import escape
from base64 import b64encode
import json
from pathlib import Path
import re
from urllib.parse import quote


ROOT = Path(__file__).resolve().parent
PRINT_EDITION = ROOT / "web/baraja-de-bolsillo.pdf"


def source_section(document, fragment):
    if not fragment:
        return document.strip()
    lines = document.splitlines()
    start = None
    for index, line in enumerate(lines):
        heading = re.fullmatch(r"(#{1,6})\s+(.+)", line)
        if heading is None:
            continue
        if start is not None and len(heading[1]) <= depth:
            return "\n".join(lines[start:index]).strip()
        if start is None:
            slug = re.sub(r"[^\w\s-]", "", heading[2].lower()).replace(" ", "-")
            if slug == fragment:
                start, depth = index, len(heading[1])
    return "\n".join(lines[start:]).strip() if start is not None else ""


def editorial_cards():
    # Las familias viajan juntas al cortar el mazo y conservan el orden de sus cartas.
    order = ("Conjuros", "Variantes", "Oficios", "Conceptos", "Realemas", "Mosaico", "Lentes", "Acuerdos",
             "Roles", "Recorridos", "Skills", "Adaptadores", "Traducciones", "Lenguaje",
             "Guías", "Herramientas", "Esquemas", "Plantillas", "Memoria", "Lecturas",
             "Semilla", "En estudio", "Propuestas", "Histórico")
    families = {name: [] for name in order}
    for filename in ("cartas.json", "estudio.json", "acuerdos.json", "oficios.json"):
        for card in json.loads((ROOT / filename).read_text(encoding="utf-8")):
            families.setdefault(card["grupo"], []).append(card)
    for family in families.values():
        yield from family


def published_cards(library, *, source_path=None, source_content=None):
    """Vincula cada carta con la fuente pública o con la identidad registrada."""
    catalog = {entry["path"]: entry for entry in library.catalog_payload()["items"]}
    nodes = {node["id"]: node for node in library.registry["nodes"]}
    documents = {}
    for card in editorial_cards():
        path, _, fragment = card["fuente"].partition("#")
        if source_path is not None and path != source_path:
            continue
        node = nodes.get(card.get("pieza"))
        if "pieza" in card and (not node or node["path"] != path):
            continue
        entry = catalog.get(path)
        if entry:
            if path not in documents:
                documents[path] = source_content if source_content is not None else library.read_document(path)
            section = source_section(documents[path], fragment)
            if section and Path(path).suffix in (".json", ".toml"):
                section = f"```{Path(path).suffix[1:]}\n{section}\n```"
        elif node and not fragment:
            # Un ID registrado acredita la procedencia. Sólo la Biblioteca publica archivos.
            entry = {"path": path, "status": node["status"], "category": node["kind"], "editorial": True}
            section = f"## {card['nombre']}\n\n{card['sentido']}\n\n**Ejemplo.** {card['ejemplo']}\n\n**Alcance.** {card['nota']}"
        else:
            continue
        if card["grupo"] in ("Conjuros", "Oficios") and entry["status"] != "active":
            continue
        if card["grupo"] == "Mosaico" and not (
            entry["category"] == "investigación"
            or (entry["category"] == "tesela" and entry["status"] == "active")
        ):
            continue
        state = card.get("estado", "documentada")
        if entry["status"] == "superseded":
            state = "histórica · reemplazada"
        elif entry["category"] == "investigación":
            state = "candidata"
        elif node or card["grupo"] in ("Conjuros", "Variantes", "Oficios"):
            state = "activa"
        if section:
            yield {**card, "estado": state}, section, entry


def render_deck(library, standalone=False):
    groups = {}
    sources = []
    cards = list(published_cards(library))
    for number, (card, section, entry) in enumerate(cards, 1):
        path, _, fragment = card["fuente"].partition("#")
        slug = escape(card["id"])
        title = escape(card["nombre"])
        spell = card["grupo"] in ("Conjuros", "Oficios")
        kind = {"Conjuros": "Conjuro", "Oficios": "Conjuro de oficio", "Conceptos": "Concepto", "Lentes": "Lente"}.get(card["grupo"], escape(card["grupo"]))
        if spell and fragment:
            kind = "Variante de " + escape(Path(path).stem.capitalize())
        source_label = "Ver ficha de estudio" if entry.get("editorial") else "Leer fuente"
        print_reference = ""
        code_note = ""
        if card["grupo"] == "Mosaico":
            kind = "Tesela activa" if entry["category"] == "tesela" else "Candidata en investigación"
            source_label = "Ver ficha y código"
            code = card["codigo"]
            print_reference = f'<small class="referencia-impresa">Código · {escape(Path(code["ruta"]).name)}</small>'
            code_note = (f'<h3>En el código</h3><code class="ruta">{escape(code["ruta"])}</code>'
                         f'<pre class="muestra"><code>{escape(code["fragmento"])}</code></pre>')
        label = kind if card["grupo"] == "Mosaico" else f"{kind} · {escape(card['estado'])}"
        groups.setdefault(card["grupo"], []).append(f"""
<article class="carta" id="{slug}" tabindex="-1" aria-labelledby="nombre-{slug}">
  <header class="estampa" data-simbolo="{slug}" aria-hidden="true"></header>
  <div class="lectura"><p class="tipo">{label}</p><h3 id="nombre-{slug}">{title}</h3>
    <p class="pregunta">{escape(card['pregunta'])}</p>
    <p class="efecto">{escape(card['sentido'])}</p>
    <p class="ejemplo"><strong>{'Invocación' if spell else 'Ejemplo'}</strong> {escape(card['ejemplo'])}</p>
    <p class="detalle"><strong>{'Nombre' if spell else 'Alcance'}</strong> {escape(card['nota'])}</p>
  </div><footer class="fuentes"><span class="folio">{number:03d} / {len(cards):03d}</span> <a href="#fuente-{slug}" aria-label="{source_label} · {title}">{source_label}</a>{print_reference}</footer>
</article>""")
        document_link = "" if standalone or entry.get("editorial") else f'<a href="/#{quote(card["fuente"], safe="")}">Abrir en el Grimorio</a>'
        heading = "Ficha de estudio" if entry.get("editorial") else "Fuente"
        identity = f'<code class="ruta">{escape(card["pieza"])}</code> ' if "pieza" in card else ""
        sources.append(f"""
<section id="fuente-{slug}" class="glosa" data-source="{escape(card['fuente'])}" tabindex="-1" aria-labelledby="lectura-{slug}">
  <h2 id="lectura-{slug}">{heading} de {title}</h2>{identity}<code class="ruta">{escape(card['fuente'])}</code>
  <nav><a href="#{slug}">Volver a {title}</a> {document_link}</nav>{code_note}<pre class="markdown-source">{escape(section)}</pre>
</section>""")

    sections = []
    family_links = []
    for name, items in groups.items():
        if not items:
            continue
        slug = name.lower().replace(" ", "-")
        family_links.append(f'<a href="#{slug}">{escape(name)} ({len(items)})</a>')
        sections.append(f'<section class="familia" id="{slug}" aria-labelledby="titulo-{slug}">'
                        f'<h2 id="titulo-{slug}">{name}</h2><div class="pliego">{"".join(items)}</div></section>')
    library_paths = ""
    print_url = "/baraja-de-bolsillo.pdf"
    cubierta = "/miyu-lunar.webp"
    if standalone:
        cubierta = "data:image/webp;base64," + b64encode((ROOT / "web/miyu-lunar.webp").read_bytes()).decode("ascii")
        if PRINT_EDITION.is_file():
            print_url = "data:application/pdf;base64," + b64encode(PRINT_EDITION.read_bytes()).decode("ascii")
        css = "\n".join((ROOT / "web" / name).read_text(encoding="utf-8")
                        for name in ("cartas.css", "luna.css"))
        js = "\n".join((ROOT / "web" / name).read_text(encoding="utf-8")
                       for name in ("markdown.js", "cartas.js"))
        styles, script = f"<style>{css}</style>", f"<script>{js}</script>"
    else:
        styles = '<link rel="stylesheet" href="/cartas.css"><link rel="stylesheet" href="/navegacion.css"><link rel="stylesheet" href="/luna.css">'
        script = '<script src="/markdown.js"></script><script src="/cartas.js"></script>'
        paths = [doc["path"] for doc in library.catalog_payload()["items"]]
        library_paths = f' data-library-paths="{escape(json.dumps(paths, ensure_ascii=False))}"'
    navigation = "" if standalone else (
        '<nav class="vistas" aria-label="Vistas del Grimorio"><a href="/">Biblioteca</a>'
        '<a href="/cartas" aria-current="page">Baraja</a></nav>'
    )
    download = (f'<a href="{print_url}" download="baraja-de-bolsillo.pdf">PDF para imprenta</a>'
                if PRINT_EDITION.is_file() else "")
    return f"""<!doctype html>
<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Baraja de Nairalia · Conjuros, conceptos y teselas</title>{styles}</head><body>
<a class="saltar" href="#mazo">Saltar al mazo</a>{navigation}
<header class="portada"><div class="envoltura cubierta">
<div class="texto-cubierta"><p class="firma">Nya<span>//</span>magia</p><h1>Baraja de <em>Nairalia</em></h1>
<p class="instruccion">Elegí una familia o sacá una carta. Leé la pregunta, probá tu respuesta y contrastala con el caso y su fuente.</p>
<div class="acciones-cubierta"><button type="button" id="sacar" hidden>Sacar una carta</button><a href="#mazo">Explorar las familias</a></div></div>
<div class="retrato"><img src="{cubierta}" width="850" height="850" alt="Miyu sostiene tres cartas bajo una luna de neón."></div></div></header>
<main id="mazo" class="envoltura"{library_paths}><nav class="controles" aria-label="Recorrer el mazo">
<details class="indice-familias"><summary>Elegir familia <span>({len(family_links)})</span></summary><div>{"".join(family_links)}</div></details>
<span class="tirada">{len(cards)} cartas</span>{download}<button type="button" id="imprimir" hidden>Imprimir en A4</button>
</nav>{"".join(sections)}{"".join(sources)}</main>{script}</body></html>"""
