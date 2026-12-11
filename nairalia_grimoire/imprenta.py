"""Compone la baraja en PDF a corte, con una cara por página para imposición."""

import argparse
from functools import lru_cache
from hashlib import sha256
from io import BytesIO
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from xml.sax.saxutils import escape
from urllib.parse import unquote
from xml.etree import ElementTree

from cartas import published_cards
from server import RepositoryLibrary

try:
    import reportlab
except ModuleNotFoundError:
    if __name__ == "__main__":
        raise SystemExit("Para generar el PDF, instalá ReportLab en este entorno: "
                         "python -m pip install reportlab") from None
    raise
from reportlab.lib.colors import CMYKColor, HexColor
from reportlab.graphics import renderPDF
from reportlab.graphics.shapes import Drawing
from reportlab.graphics.svgpath import SvgPath
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph


BLEED = 3 * mm
WIDTH, HEIGHT = 69 * mm, 94 * mm
TRIM = (BLEED, BLEED, WIDTH - BLEED, HEIGHT - BLEED)
SAFE = BLEED + 5 * mm
TEXT_WIDTH = WIDTH - 2 * SAFE
# Edición lunar (pantalla): el PDF comparte la paleta neón de luna.css. Es una tirada
# de tinta densa sobre fondo noche, no la económica de papel claro de antes.
PAPER = HexColor("#1b1422")  # noche / panel-lunar: fondo de la carta
INK = HexColor("#fff0fa")    # letra-lunar: cuerpo de texto
PINK = HexColor("#ff73bf")   # láser
LILAC = HexColor("#c6beff")  # lila
HEADER = HexColor("#2a1d31")  # halo oscuro de la cabecera (como la estampa del web)
FAMILIES = (
    HexColor("#ff98ce"),  # rosa
    HexColor("#c4b6ff"),  # lila
    HexColor("#f9b0ce"),  # rosa suave
    HexColor("#b1dcef"),  # celeste lunar
    HexColor("#e6a6da"),  # orquídea
    HexColor("#a9c7ff"),  # índigo claro
)
REGULAR, BOLD = "NairaliaRegular", "NairaliaBold"


def load_fonts():
    if BOLD in pdfmetrics.getRegisteredFontNames():
        return
    # DejaVu y Arial cubren también las vocales con macrón de las etimologías.
    windows = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
    for folder, regular, bold in (
        (Path("/usr/share/fonts/truetype/dejavu"), "DejaVuSans.ttf", "DejaVuSans-Bold.ttf"),
        (Path("/usr/share/fonts/dejavu-sans-fonts"), "DejaVuSans.ttf", "DejaVuSans-Bold.ttf"),
        (Path("/usr/share/fonts/TTF"), "DejaVuSans.ttf", "DejaVuSans-Bold.ttf"),
        (windows, "arial.ttf", "arialbd.ttf"),
        (Path(reportlab.__file__).parent / "fonts", "Vera.ttf", "VeraBd.ttf"),
    ):
        if (folder / regular).is_file() and (folder / bold).is_file():
            pdfmetrics.registerFont(TTFont(REGULAR, str(folder / regular)))
            pdfmetrics.registerFont(TTFont(BOLD, str(folder / bold)))
            return
    raise ValueError("Faltan fuentes TrueType. Instalá DejaVu Sans con su variante en negrita.")


def paragraph(text, size, *, bold=False, color=INK, leading=None):
    font_name = BOLD if bold else REGULAR
    glyphs = pdfmetrics.getFont(font_name).face.charToGlyph
    missing = sorted({char for char in text if not char.isspace() and not glyphs.get(ord(char))})
    if missing:
        raise ValueError(f"La fuente carece de estos caracteres: {''.join(missing)}. Instalá DejaVu Sans.")
    style = ParagraphStyle("carta", fontName=font_name, fontSize=size,
                           leading=leading or size * 1.23, textColor=color)
    block = Paragraph(escape(text), style)
    block.wrap(TEXT_WIDTH, HEIGHT)
    return block


def place(canvas, block, top):
    bottom = top - block.height
    block.drawOn(canvas, SAFE, bottom)
    return bottom


def family_color(family):
    fixed = {"Conjuros": 0, "Conceptos": 1, "Mosaico": 2}
    color = fixed.get(family, sha256(family.encode("utf-8")).digest()[0] % len(FAMILIES))
    return FAMILIES[color]


@lru_cache(maxsize=1)
def original_seals():
    """Reutiliza las planchas vectoriales de la Baraja web, dibujadas con grupos y trazos."""
    css = (Path(__file__).parent / "web/cartas.css").read_text(encoding="utf-8")
    seals = {}
    for name, encoded in re.findall(r'\[data-simbolo="([^"]+)"\]\s*\{\s*--sello:\s*url\("data:image/svg\+xml,([^"]+)"\)', css):
        drawing = Drawing(48, 48)
        svg = ElementTree.fromstring(unquote(encoded))
        for parent in svg.iter():
            for path in parent.findall("{http://www.w3.org/2000/svg}path"):
                style = {**parent.attrib, **path.attrib}
                drawing.add(SvgPath(style["d"],
                                    strokeColor=LILAC if style.get("stroke", "none") != "none" else None,
                                    fillColor=LILAC if style.get("fill") != "none" else None,
                                    strokeWidth=float(style.get("stroke-width", 1)),
                                    strokeLineCap=1, strokeLineJoin=1))
        seals[name] = drawing
    return seals


def stamp(canvas, card, y):
    """Órbita de la familia con la plancha original, o su constelación editorial."""
    family = card["grupo"]
    x, r = SAFE + 11, 10
    canvas.setStrokeColor(LILAC)
    canvas.setLineWidth(0.6)
    canvas.circle(x, y, r, stroke=1, fill=0)
    canvas.line(x - r - 4, y, x - r + 2, y)
    canvas.line(x + r - 2, y, x + r + 4, y)
    seal = original_seals().get(card["id"])
    if seal is not None:
        canvas.saveState()
        canvas.translate(x - 7, y + 7)
        canvas.scale(14 / 48, -14 / 48)
        renderPDF.draw(seal, canvas, 0, 0)
        canvas.restoreState()
        return
    bits = sha256(family.encode("utf-8")).digest()
    points = [(x - 6, y + (bits[0] % 7 - 3)), (x, y + (bits[1] % 5 + 1)),
              (x + 6, y - (bits[2] % 5 + 1))]
    canvas.setFillColor(LILAC)
    for a, b in zip(points, points[1:]):
        canvas.line(*a, *b)
    for px, py in points:
        canvas.circle(px, py, 1.0, stroke=0, fill=1)


def folio(canvas, color, number):
    canvas.setFillColor(color)
    canvas.setFont(BOLD, 7.2)
    canvas.drawString(SAFE, SAFE + 1, "NAIRALIA")
    canvas.drawRightString(WIDTH - SAFE, SAFE + 1, number)
    # Firma de autoría: la baraja es obra de Miyu Rory Schrank y su IA Nairalia.
    canvas.setFont(BOLD, 4.4)
    canvas.drawCentredString(WIDTH / 2, SAFE + 1.4, "Miyu Rory Schrank · Nairalia")


def lunar_header(canvas, accent, y):
    """Serigrafía de la edición: pistas que salen del sello hasta una luna creciente."""
    canvas.setFillColor(HEADER)
    bottom = y - 16
    canvas.rect(0, bottom, WIDTH, HEIGHT - bottom, stroke=0, fill=1)
    canvas.setFillColor(accent)
    canvas.rect(0, bottom - 1.5, WIDTH, 1.5, stroke=0, fill=1)
    x = WIDTH - SAFE - 12
    canvas.setStrokeColor(LILAC)
    canvas.setLineWidth(0.65)
    for n in range(2):
        start = SAFE + 27 + n * 3
        bend = x - 35 + n * 4
        yy = y - 4 + n * 3
        canvas.lines([(start, yy, bend, yy), (bend, yy, bend + 6, yy + 6),
                      (bend + 6, yy + 6, x - 16, yy + 6)])
        canvas.circle(start, yy, 1.1, stroke=1, fill=0)
    # Dos curvas limitan la media luna: ningún efecto de transparencia depende del RIP.
    moon = canvas.beginPath()
    moon.moveTo(x + 5, y + 11)
    moon.curveTo(x - 12, y + 12, x - 14, y - 11, x + 3, y - 11)
    moon.curveTo(x + 6, y - 11, x + 9, y - 10, x + 11, y - 7)
    moon.curveTo(x - 3, y - 10, x - 6, y + 4, x + 5, y + 11)
    moon.close()
    canvas.drawPath(moon, fill=1, stroke=0)
    star = canvas.beginPath()
    star.moveTo(x + 7, y + 7)
    for px, py in ((8, 3), (12, 2), (8, 1), (7, -3), (6, 1), (2, 2), (6, 3)):
        star.lineTo(x + px, y + py)
    star.close()
    canvas.setFillColor(LILAC)
    canvas.drawPath(star, fill=1, stroke=0)


def front(canvas, card, number):
    family = card["grupo"]
    accent = family_color(family)
    canvas.setFillColor(PAPER)
    canvas.rect(0, 0, WIDTH, HEIGHT, stroke=0, fill=1)
    top = HEIGHT - SAFE
    category = paragraph(family.upper(), 8.2, bold=True, color=accent)
    lunar_header(canvas, accent, top - category.height - 19)
    top = place(canvas, category, top)
    stamp(canvas, card, top - 19)
    top -= 45
    for size in (18, 16, 14, 12):
        title = paragraph(card["nombre"], size, bold=True, color=accent, leading=size * 1.11)
        question = paragraph(card["pregunta"], 11.2, leading=14)
        remaining = top - title.height - 17 - question.height
        if remaining >= SAFE + 16:
            break
    else:
        raise ValueError(f"{card['id']}: el frente necesita un nombre o una pregunta más breves")
    top = place(canvas, title, top)
    canvas.setStrokeColor(PINK)
    canvas.setLineWidth(1.15)
    canvas.lines([(SAFE, top - 8, SAFE + 20, top - 8),
                  (SAFE + 24, top - 9, SAFE + 27, top - 6)])
    place(canvas, question, top - 17)
    folio(canvas, accent, number)


def back(canvas, card, number):
    accent = family_color(card["grupo"])
    canvas.setFillColor(PAPER)
    canvas.rect(0, 0, WIDTH, HEIGHT, stroke=0, fill=1)
    canvas.setFillColor(accent)
    canvas.rect(0, HEIGHT - BLEED - 1.5 * mm, WIDTH, BLEED + 1.5 * mm, stroke=0, fill=1)
    canvas.setFillColor(PINK)
    canvas.rect(0, HEIGHT - BLEED - 1.5 * mm, WIDTH * .66, 1.3, stroke=0, fill=1)
    canvas.setFillColor(LILAC)
    canvas.rect(WIDTH * .68, HEIGHT - BLEED - 1.5 * mm, WIDTH * .32, 1.3, stroke=0, fill=1)
    spell = card["grupo"] == "Conjuros"
    sections = (("IDEA", card["sentido"]), ("INVOCACIÓN" if spell else "EJEMPLO", card["ejemplo"]),
                ("NOMBRE Y USO" if spell else "ALCANCE", card["nota"]))
    identity = " · ".join(str(card[key]) for key in ("pieza", "estado") if card.get(key))
    metadata = paragraph(identity, 7.4, color=accent) if identity else None
    metadata_bottom = SAFE + 12
    footer_top = metadata_bottom + (metadata.height + 4 if metadata else 0)
    top = HEIGHT - SAFE
    for size in (10, 9.5, 9, 8.5):
        blocks = [(paragraph(label, 7.3, bold=True, color=accent),
                   paragraph(content, size, leading=size * 1.20)) for label, content in sections]
        needed = sum(label.height + body.height + 1 for label, body in blocks) + 8
        if needed <= top - footer_top:
            break
    else:
        raise ValueError(f"{card['id']}: el dorso necesita una síntesis más breve para cuerpo de 8,5 pt")
    for label, body in blocks:
        top = place(canvas, label, top) - 1
        top = place(canvas, body, top) - 4
    if metadata:
        metadata.drawOn(canvas, SAFE, metadata_bottom)
    folio(canvas, accent, number)


def deck_bytes(cards, families=()):
    """Respeta el orden y el folio del catálogo, incluso en una tirada parcial."""
    cards = list(cards)
    if not cards:
        raise ValueError("La baraja no contiene cartas publicables")
    available = {card["grupo"] for card, _, _ in cards}
    selected = set(families or available)
    unknown = selected - available
    if unknown:
        raise ValueError(f"Familias desconocidas: {', '.join(sorted(unknown))}. "
                         f"Familias disponibles: {', '.join(sorted(available))}")
    load_fonts()
    output = BytesIO()
    canvas = Canvas(output, pagesize=(WIDTH, HEIGHT), trimBox=TRIM,
                    bleedBox=(0, 0, WIDTH, HEIGHT), pageCompression=1,
                    invariant=1, initialFontName=REGULAR, lang="es-AR")
    canvas.setTitle("Baraja de Nairalia")
    canvas.setAuthor("Angel Naira")
    canvas.setSubject("Cartas de estudio en orden frente y dorso")
    for index, (card, _section, _entry) in enumerate(cards, 1):
        if card["grupo"] not in selected:
            continue
        number = f"{index:03d} / {len(cards):03d}"
        front(canvas, card, number)
        canvas.showPage()
        back(canvas, card, number)
        canvas.showPage()
    canvas.save()
    return output.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--familia", action="append", metavar="NOMBRE",
                        help="Imprimir esta familia. Podés repetir la opción y se conserva el folio original.")
    args = parser.parse_args()
    cards = list(published_cards(RepositoryLibrary(args.repo.resolve())))
    try:
        output = deck_bytes(cards, args.familia)
    except ValueError as exc:
        parser.error(str(exc))
    count = sum(1 for card, _, _ in cards if not args.familia or card["grupo"] in args.familia)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=args.output.parent, delete=False) as temporary:
        path = Path(temporary.name)
    try:
        path.write_bytes(output)
        path.replace(args.output)
    finally:
        path.unlink(missing_ok=True)
    print(f"{args.output} · {count} cartas · {2 * count} páginas")


if __name__ == "__main__":
    main()
