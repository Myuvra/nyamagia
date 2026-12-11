from importlib.util import find_spec
from io import BytesIO
import json
from pathlib import Path
import sys
import unittest


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
AVAILABLE = find_spec("reportlab") and find_spec("pypdf")
if AVAILABLE:
    from cartas import PRINT_EDITION, published_cards
    from imprenta import deck_bytes, original_seals
    from pypdf import PdfReader
    from server import RepositoryLibrary


@unittest.skipUnless(AVAILABLE, "La verificación PDF requiere reportlab y pypdf")
class PrintDeckTest(unittest.TestCase):
    def test_original_cards_keep_their_engravings(self):
        path = Path(__file__).resolve().parents[1] / "cartas.json"
        originals = json.loads(path.read_text(encoding="utf-8"))
        self.assertTrue(all(original_seals()[card["id"]].contents for card in originals))

    def setUp(self):
        self.cards = [
            (dict(id=str(i), grupo=family, nombre=f"Pieza {i}", pregunta=f"¿Cuándo abre {i}?",
                  sentido="Quién puede abrir la puerta.", ejemplo=f"Ejemplo práctico {i}.",
                  nota="Requiere autorización.", pieza=f"contrato-{i}", estado="propuesto"),
             "fuente pública", {})
            for i, family in enumerate(("Conjuros", "Realemas", "Mosaico", "Realemas"), 1)
        ]

    def test_subset_keeps_pairs_original_folios_and_physical_boxes(self):
        pdf = deck_bytes(self.cards, ["Realemas", "Conjuros", "Realemas"])
        self.assertEqual(pdf, deck_bytes(self.cards, ["Conjuros", "Realemas"]))
        pages = PdfReader(BytesIO(pdf)).pages
        self.assertEqual(len(pages), 6)
        for n, original in enumerate((1, 2, 4)):
            face, back = pages[n * 2], pages[n * 2 + 1]
            self.assertIn(f"¿Cuándo abre {original}?", face.extract_text())
            self.assertIn("Ejemplo práctico", back.extract_text())
            self.assertIn(f"contrato-{original} · propuesto", back.extract_text())
            for page in (face, back):
                self.assertIn(f"{original:03d} / 004", page.extract_text())
                for box, coordinates in [(page.mediabox, (0, 0, 69, 94)),
                                         (page.bleedbox, (0, 0, 69, 94)),
                                         (page.trimbox, (3, 3, 66, 91))]:
                    for value, millimeters in zip(box, coordinates):
                        self.assertAlmostEqual(float(value) * 25.4 / 72, millimeters, places=3)
                for font in page["/Resources"]["/Font"].get_object().values():
                    descriptor = font.get_object()["/FontDescriptor"].get_object()
                    self.assertIn("/FontFile2", descriptor)

    def test_unknown_family_and_oversized_copy_are_actionable(self):
        with self.assertRaisesRegex(ValueError, "Familias disponibles: Conjuros, Mosaico, Realemas"):
            deck_bytes(self.cards, ["Error"])
        self.cards[0][0]["nota"] = "Este párrafo no cabe. " * 200
        with self.assertRaisesRegex(ValueError, "1: el dorso"):
            deck_bytes(self.cards)

    def test_published_pdf_matches_the_live_catalog(self):
        repo = Path(__file__).resolve().parents[3]
        cards = list(published_cards(RepositoryLibrary(repo)))
        pages = PdfReader(PRINT_EDITION).pages
        self.assertEqual(len(pages), 2 * len(cards))
        for i, (card, _, _) in enumerate(cards):
            with self.subTest(card=card["id"]):
                front = "".join(pages[2 * i].extract_text().split())
                back = "".join(pages[2 * i + 1].extract_text().split())
                number = f"{i + 1:03d}/{len(cards):03d}"
                self.assertIn(number, front)
                self.assertIn(number, back)
                self.assertIn("".join(card["pregunta"].split()), front)
                self.assertIn("".join(card["sentido"].split()), back)


if __name__ == "__main__":
    unittest.main()
