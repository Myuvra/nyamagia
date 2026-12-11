from __future__ import annotations

import json
from base64 import b64decode
from html.parser import HTMLParser
from html import unescape
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
MODULE_ROOT = REPO_ROOT / "tools" / "nairalia_grimoire"
sys.path.insert(0, str(MODULE_ROOT))

from server import DocumentNotAllowed, RepositoryLibrary, create_server  # noqa: E402
from cartas import PRINT_EDITION, editorial_cards, published_cards, render_deck  # noqa: E402


class DeckMarkup(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.cards = set()
        self.ids = []
        self.links = []
        self.resources = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "article" and attrs.get("class") == "carta":
            self.cards.add(attrs["id"])
        if tag == "a":
            self.links.append(attrs["href"])
        if tag in ("script", "link"):
            self.resources.extend(attrs[key] for key in ("href", "src") if key in attrs)


class RepositoryLibraryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.library = RepositoryLibrary(REPO_ROOT)
        cls.catalog = cls.library.catalog_payload()

    def test_catalog_exposes_the_language_families_and_identity(self) -> None:
        categories = {item["category"] for item in self.catalog["items"]}

        self.assertEqual("Nairalia", self.catalog["identity"])
        self.assertTrue(
            {"conjuro", "realema", "contrato", "rol", "workflow", "guía"}
            <= categories
        )
        self.assertGreaterEqual(self.catalog["stats"]["documents"], 30)
        self.assertGreaterEqual(self.catalog["stats"]["relations"], 100)
        self.assertEqual(
            len(self.catalog["items"]),
            len({item["path"] for item in self.catalog["items"]}),
        )

    def test_registered_spell_has_navigable_relations(self) -> None:
        ferralia = next(item for item in self.catalog["items"] if item["nodeId"] == "SP-FERRALIA")
        relation_nodes = {
            relation["other"] for relation in self.catalog["relations"][ferralia["nodeId"]]
        }

        self.assertTrue(relation_nodes)
        self.assertIn("ROLE-ARTIFICE", relation_nodes)

    def test_standalone_cards_and_source_sections_work_without_network(self) -> None:
        page = render_deck(self.library, standalone=True)
        deck = DeckMarkup(page)
        self.assertFalse(deck.resources)
        downloads = [link for link in deck.links if not link.startswith("#")]
        self.assertEqual(1, len(downloads))
        self.assertTrue(downloads[0].startswith("data:application/pdf;base64,"))
        self.assertEqual(PRINT_EDITION.read_bytes(), b64decode(downloads[0].split(",", 1)[1], validate=True))
        self.assertIn("window.print()", page)
        self.assertIn("const GrimorioMarkdown", page)
        self.assertIn('data-source=".agents/nyamagia/spells/mnemosia.md#hilito"', page)
        self.assertIn("@media print", page)
        hilito = page.split('id="fuente-hilito"', 1)[1].split("</section>", 1)[0]
        self.assertIn("## Hilito", hilito)
        self.assertNotIn("## Procedure", hilito)

    def test_study_deck_covers_every_identity_and_public_document(self) -> None:
        published = list(published_cards(self.library))
        cards = [card for card, _, _ in published]
        expected = {node["id"] for node in self.library.registry["nodes"]}
        self.assertCountEqual(expected, [c["pieza"] for c in cards if "pieza" in c])
        self.assertEqual(len(cards), len({c["nombre"] for c in cards}))
        realemas = {node["id"] for node in self.library.registry["nodes"] if node["kind"] == "realema"}
        self.assertEqual(realemas, {c["pieza"] for c in cards if c["grupo"] == "Realemas"})
        self.assertEqual([c["id"] for c in editorial_cards()], [c["id"] for c in cards])
        paths = {c["fuente"].partition("#")[0] for c in cards}
        self.assertFalse({entry["path"] for entry in self.catalog["items"]} - paths)
        for card, _, entry in published:
            with self.subTest(card=card["id"]):
                for field in ("nombre", "grupo", "pregunta", "sentido", "ejemplo", "nota", "estado"):
                    self.assertTrue(card[field].strip())
                if entry["status"] == "superseded":
                    self.assertIn("reemplazada", card["estado"])
                if entry.get("editorial"):
                    with self.assertRaises(DocumentNotAllowed):
                        self.library.read_document(entry["path"])

    def test_mosaic_preserves_source_status_and_quotes_maintained_code(self) -> None:
        page = render_deck(self.library, standalone=True)
        self.assertIn('href="#mosaico"', page)
        editorial = json.loads((MODULE_ROOT / "cartas.json").read_text(encoding="utf-8"))
        tiles = [card for card in editorial if card["grupo"] == "Mosaico"]
        active = {n["path"] for n in self.library.registry["nodes"]
                  if n["kind"] == "tesela" and n["status"] == "active"}
        research = {e["path"] for e in self.catalog["items"] if e["category"] == "investigación"}
        mapped = {card["fuente"].partition("#")[0] for card in tiles}
        self.assertEqual(active | research, mapped)
        self.assertTrue(active and research)
        for card in tiles:
            with self.subTest(card=card["id"]):
                path, _, fragment = card["fuente"].partition("#")
                face = page.split(f'<article class="carta" id="{card["id"]}"', 1)[1].split("</article>", 1)[0]
                self.assertIn("Tesela activa" if path in active else "Candidata en investigación", face)
                if path in research:
                    self.assertTrue(fragment)
                code = card["codigo"]
                self.assertIn(code["fragmento"], (REPO_ROOT / code["ruta"]).read_text(encoding="utf-8"))
                source = page.split(f'id="fuente-{card["id"]}"', 1)[1].split("</section>", 1)[0]
                self.assertIn(code["ruta"], source)
                self.assertIn(code["fragmento"], unescape(source))

    def test_manifesto_and_signed_note_are_readable_from_the_catalog(self) -> None:
        by_id = {item["nodeId"]: item for item in self.catalog["items"]}
        self.assertIn("NY-MANIFESTO", by_id)
        essay = by_id["NY-MANIFESTO"]
        self.assertEqual("narrativa", essay["category"])
        self.assertIn("La primera persona de este ensayo corresponde a Miyu.", self.library.read_document(essay["path"]))
        readers = {
            edge["other"] for edge in self.catalog["relations"][essay["nodeId"]]
            if edge["direction"] == "in" and edge["relation"] == "reads"
        }
        self.assertTrue({"CO-PHILOSOPHY", "NY-INDEX", "WF-ADOPTION"} <= readers)
        self.assertIn("Si me decís «lo probé y sigue pasando»", self.library.read_document(by_id["CO-PHILOSOPHY"]["path"]))

    def test_teselas_filter_separates_pieces_from_guides_and_historical_paths(self) -> None:
        with tempfile.TemporaryDirectory() as workspace:
            root = Path(workspace) / ".agents/nyamagia"
            for name in ("teselas", "snippets", "templates"):
                (root / name).mkdir(parents=True)
            old_template = ".agents/nyamagia/templates/snippet.md"
            nodes = [{"id": "TPL-SNIPPET", "path": old_template, "status": "superseded"}]
            (root / "registry.json").write_text(json.dumps({"nodes": nodes, "edges": []}))
            (root / "preferences.json").write_text("{}")
            for path in ("teselas/README.md", "snippets/README.md", "teselas/receta.md",
                         "snippets/previa.md", "templates/snippet.md", "templates/tesela.md"):
                (root / path).write_text("# " + path, encoding="utf-8")

            library = RepositoryLibrary(workspace)
            by_path = {item["path"]: item["category"] for item in library.catalog_payload()["items"]}
            self.assertEqual({"teselas/receta.md", "snippets/previa.md"}, {
                path.removeprefix(".agents/nyamagia/") for path, kind in by_path.items() if kind == "tesela"
            })
            self.assertEqual("guía", by_path[".agents/nyamagia/teselas/README.md"])
            self.assertEqual("plantilla", by_path[".agents/nyamagia/templates/tesela.md"])
            self.assertEqual("histórico", by_path[old_template])
            self.assertEqual("# snippets/previa.md", library.read_document(".agents/nyamagia/snippets/previa.md"))

    def test_document_reads_are_confined_to_the_discovered_catalog(self) -> None:
        spell = next(item for item in self.catalog["items"] if item["category"] == "conjuro")
        content = self.library.read_document(spell["path"])

        self.assertIn("# ", content)
        for forbidden in ("../AGENTS.md", "AGENTS.md", str(REPO_ROOT / "AGENTS.md")):
            with self.subTest(forbidden=forbidden):
                with self.assertRaises(DocumentNotAllowed):
                    self.library.read_document(forbidden)


class HttpApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.server = create_server(REPO_ROOT, "127.0.0.1", 0)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_address[1]}"

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def read_json(self, path: str) -> tuple[dict, urllib.response.addinfourl]:
        response = urllib.request.urlopen(self.base_url + path, timeout=3)
        return json.loads(response.read()), response

    def test_catalog_and_document_endpoints(self) -> None:
        catalog, response = self.read_json("/api/catalog")
        spell = next(item for item in catalog["items"] if item["category"] == "conjuro")
        document, _ = self.read_json(
            "/api/document?path=" + urllib.parse.quote(spell["path"])
        )

        self.assertEqual("nosniff", response.headers["X-Content-Type-Options"])
        self.assertEqual(spell["path"], document["path"])
        self.assertIn("content", document)

    def test_api_rejects_unknown_or_traversing_paths(self) -> None:
        request = self.base_url + "/api/document?path=" + urllib.parse.quote("../AGENTS.md")

        try:
            urllib.request.urlopen(request, timeout=3)
        except urllib.error.HTTPError as error:
            try:
                self.assertEqual(403, error.code)
            finally:
                error.close()
        else:
            self.fail("La API aceptó una ruta con traversal.")

    def test_root_serves_the_accessible_application_shell(self) -> None:
        response = urllib.request.urlopen(self.base_url + "/", timeout=3)
        body = response.read().decode("utf-8")

        self.assertIn("Grimorio de Nairalia", body)
        self.assertIn("Content-Security-Policy", response.headers)
        self.assertIn('href="/" aria-current="page">Biblioteca', body)
        self.assertIn('href="/cartas">Baraja', body)

    def test_print_edition_is_served_as_pdf(self) -> None:
        with urllib.request.urlopen(self.base_url + "/baraja-de-bolsillo.pdf") as response:
            self.assertEqual("application/pdf", response.headers.get_content_type())
            self.assertEqual(PRINT_EDITION.read_bytes(), response.read())

    def test_document_and_deck_links_match_in_both_directions(self) -> None:
        with urllib.request.urlopen(self.base_url + "/cartas") as response:
            page = response.read().decode("utf-8")
        self.assertIn('href="/cartas" aria-current="page">Baraja', page)
        self.assertIn('src="/markdown.js"', page)
        deck = DeckMarkup(page)
        library = RepositoryLibrary(REPO_ROOT)
        by_path = {}
        for card, _, entry in published_cards(library):
            if entry.get("editorial"):
                self.assertNotIn("/#" + urllib.parse.quote(card["fuente"], safe=""), deck.links)
                continue
            self.assertIn("/#" + urllib.parse.quote(card["fuente"], safe=""), deck.links)
            path = card["fuente"].partition("#")[0]
            by_path.setdefault(path, []).append({"id": card["id"], "nombre": card["nombre"]})
        for path, expected in by_path.items():
            with self.subTest(path=path):
                url = self.base_url + "/api/document?" + urllib.parse.urlencode({"path": path})
                with urllib.request.urlopen(url, timeout=3) as response:
                    self.assertEqual(expected, json.load(response)["cards"])

    def test_cards_cover_registered_spells_and_resolve_their_sources(self) -> None:
        with urllib.request.urlopen(self.base_url + "/cartas") as response:
            page = response.read().decode("utf-8")
            self.assertEqual("text/html", response.headers.get_content_type())
        deck = DeckMarkup(page)
        nodes = RepositoryLibrary(REPO_ROOT).registry["nodes"]
        spells = {Path(n["path"]).stem for n in nodes if n["kind"] == "spell" and n["status"] == "active"}
        self.assertLessEqual(spells | {"hilito", "tesela", "realema", "parecencia", "formula"}, deck.cards)
        editorial = list(editorial_cards())
        self.assertEqual({item["id"] for item in editorial}, deck.cards)
        for item in editorial:
            if item["grupo"] == "Conjuros":
                self.assertIn(Path(item["fuente"].split("#")[0]).stem, spells)
        self.assertEqual(len(deck.ids), len(set(deck.ids)))
        self.assertLessEqual({link[1:] for link in deck.links if link.startswith("#")}, set(deck.ids))
        for card in deck.cards:
            self.assertIn("#fuente-" + card, deck.links)
        self.assertIn("me pareció", page)
        for asset in deck.resources:
            with urllib.request.urlopen(urllib.parse.urljoin(self.base_url + "/cartas", asset)) as response:
                self.assertEqual(200, response.status)


if __name__ == "__main__":
    unittest.main()
