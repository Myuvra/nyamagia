#!/usr/bin/env python3
"""Servidor local read-only para explorar el idioma de Nairalia."""

from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import re
import sys
import webbrowser
from collections import Counter, defaultdict
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, unquote, urlsplit

from cartas import published_cards, render_deck


MAX_DOCUMENT_BYTES = 2 * 1024 * 1024
LOOPBACK_HOSTS = {"127.0.0.1", "localhost", "::1"}
WEB_ROOT = Path(__file__).resolve().parent / "web"


class DocumentNotAllowed(ValueError):
    """La ruta pedida no pertenece al catálogo público del Grimorio."""


def _frontmatter_and_body(text: str) -> tuple[dict[str, str], str]:
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, "\n".join(lines)
    metadata: dict[str, str] = {}
    closing = None
    for index, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            closing = index
            break
        if ":" in line:
            key, value = line.split(":", 1)
            metadata[key.strip()] = value.strip().strip('"\'')
    if closing is None:
        return {}, "\n".join(lines)
    return metadata, "\n".join(lines[closing + 1 :])


def _title_from(text: str, path: Path) -> tuple[str, dict[str, str], str]:
    metadata, body = _frontmatter_and_body(text)
    heading = re.search(r"^#\s+(.+?)\s*$", body, flags=re.MULTILINE)
    title = metadata.get("title") or (heading.group(1) if heading else path.stem)
    return title.replace("`", ""), metadata, body


def _summary_from(body: str) -> str:
    paragraphs = re.split(r"\n\s*\n", body)
    for paragraph in paragraphs:
        candidate = paragraph.strip()
        if not candidate or candidate.startswith(("#", "```", "|", ">")):
            continue
        candidate = re.sub(r"\[([^]]+)]\([^)]+\)", r"\1", candidate)
        candidate = re.sub(r"[*_`]+", "", candidate)
        candidate = re.sub(r"\s+", " ", candidate).strip()
        if candidate:
            return candidate[:240]
    return "Fuente navegable del idioma de Nairalia."


class RepositoryLibrary:
    """Descubre un catálogo acotado y sirve sólo los documentos encontrados."""

    SOURCES = (
        (".agents/nyamagia/spells/*.md", "conjuro"),
        (".agents/nyamagia/realemas/*.md", "realema"),
        (".agents/nyamagia/contracts/*.md", "contrato"),
        (".agents/nyamagia/roles/*.md", "rol"),
        (".agents/nyamagia/workflows/*.md", "workflow"),
        (".agents/nyamagia/memory/*.md", "memoria"),
        (".agents/nyamagia/narrative/MANIFESTO.es-AR.md", "narrativa"),
        (".agents/nyamagia/narrative/LA-SEGUNDA-FRUTA.es-AR.md", "narrativa"),
        (".agents/nyamagia/templates/*.md", "plantilla"),
        (".agents/nyamagia/schemas/*.md", "esquema"),
        (".agents/nyamagia/schemas/*.schema.json", "esquema"),
        (".agents/nyamagia/teselas/*.md", "tesela"),
        (".agents/nyamagia/snippets/*.md", "tesela"),
        (".agents/nyamagia/tools/README.md", "herramienta"),
        (".agents/skills/nyamagia-*/SKILL.md", "adaptador"),
        (".codex/agents/nyamagia-*.toml", "agente"),
        (".claude/commands/ferralia.md", "adaptador"),
        ("roadmaps/open/RM-006-skills-runtime/research/mosaico-chat-configuraciones.md", "investigación"),
        ("roadmaps/open/RM-006-skills-runtime/research/germinia-chat-configuraciones-segunda-pasada.md", "investigación"),
        ("roadmaps/open/RM-006-skills-runtime/tasks/prospectar-teselas-del-repositorio.md", "prospección"),
        ("roadmaps/open/RM-006-skills-runtime/tasks/prospectar-consenso-visual.md", "prospección"),
        ("roadmaps/open/RM-006-skills-runtime/tasks/proponer-repeticion-romana.md", "propuesta"),
        ("roadmaps/open/RM-006-skills-runtime/tasks/semilla-cartalia.md", "propuesta"),
    )
    GUIDES = (
        ".agents/nyamagia/INDEX.md",
        ".agents/nyamagia/GRAMMAR.md",
        ".agents/nyamagia/SPELLBOOK.md",
        ".agents/nyamagia/ETYMOLOGY.md",
        ".agents/nyamagia/teselas/README.md",
        ".agents/nyamagia/snippets/README.md",
        "tools/cartalia/README.md",
        "tools/cartalia/kit/aprendizajes/README.md",
        "tools/nairalia_grimoire/plantillas-de-estudio.md",
    )

    def __init__(self, repo_root: Path | str) -> None:
        self.repo_root = Path(repo_root).resolve()
        self.registry = self._read_json(".agents/nyamagia/registry.json")
        self.preferences = self._read_json(".agents/nyamagia/preferences.json")
        self._catalog = self._build_catalog()
        self._allowed_paths = {
            item["path"]: (self.repo_root / item["path"]).resolve()
            for item in self._catalog["items"]
        }

    def _read_json(self, relative_path: str) -> dict[str, Any]:
        path = (self.repo_root / relative_path).resolve()
        return json.loads(path.read_text(encoding="utf-8"))

    def _discover(self) -> dict[str, str]:
        discovered: dict[str, str] = {}
        for pattern, category in self.SOURCES:
            for path in self.repo_root.glob(pattern):
                if path.is_file() and self._stays_in_repo(path):
                    discovered[path.relative_to(self.repo_root).as_posix()] = category
        for relative in self.GUIDES:
            if (self.repo_root / relative).is_file() and self._stays_in_repo(self.repo_root / relative):
                discovered[relative] = "guía"
        return discovered

    def _stays_in_repo(self, path: Path) -> bool:
        try:
            path.resolve(strict=True).relative_to(self.repo_root)
            return True
        except (OSError, ValueError):
            return False

    def _build_catalog(self) -> dict[str, Any]:
        nodes = self.registry.get("nodes", [])
        edges = self.registry.get("edges", [])
        node_by_path = {node.get("path"): node for node in nodes if node.get("path")}
        node_by_id = {node.get("id"): node for node in nodes if node.get("id")}
        items: list[dict[str, Any]] = []

        for relative_path, category in self._discover().items():
            path = (self.repo_root / relative_path).resolve()
            if path.stat().st_size > MAX_DOCUMENT_BYTES:
                continue
            text = path.read_text(encoding="utf-8")
            title, metadata, body = _title_from(text, path)
            node = node_by_path.get(relative_path, {})
            node_id = node.get("id")
            items.append(
                {
                    "id": node_id
                    or "DOC-" + hashlib.sha256(relative_path.encode("utf-8")).hexdigest()[:12],
                    "nodeId": node_id,
                    "title": title,
                    "category": "histórico" if node.get("status") == "superseded" else category,
                    "path": relative_path,
                    "summary": node.get("summary") or _summary_from(body),
                    "status": node.get("status") or metadata.get("status") or "documento",
                    "maturity": node.get("maturity") or metadata.get("maturity"),
                }
            )

        items.sort(key=lambda item: (item["category"], item["title"].casefold()))
        relations: dict[str, list[dict[str, str]]] = defaultdict(list)
        for edge in edges:
            source = edge.get("from")
            target = edge.get("to")
            relation = edge.get("relation", "related")
            reason = edge.get("reason", "")
            if source and target:
                relations[source].append(
                    {
                        "direction": "out",
                        "relation": relation,
                        "other": target,
                        "otherTitle": node_by_id.get(target, {}).get("summary", target),
                        "reason": reason,
                    }
                )
                relations[target].append(
                    {
                        "direction": "in",
                        "relation": relation,
                        "other": source,
                        "otherTitle": node_by_id.get(source, {}).get("summary", source),
                        "reason": reason,
                    }
                )

        categories = Counter(item["category"] for item in items)
        return {
            "schema": "nairalia.grimoire/catalog-v1",
            "identity": self.preferences.get("identity") or "Identidad sin nombre",
            "items": items,
            "relations": dict(relations),
            "stats": {
                "documents": len(items),
                "relations": len(edges),
                "registryNodes": len(nodes),
                "categories": dict(sorted(categories.items())),
            },
        }

    def catalog_payload(self) -> dict[str, Any]:
        return self._catalog

    def read_document(self, relative_path: str) -> str:
        normalized = relative_path.replace("\\", "/")
        path = self._allowed_paths.get(normalized)
        if path is None:
            raise DocumentNotAllowed("El documento no pertenece al catálogo público.")
        try:
            current = (self.repo_root / normalized).resolve(strict=True)
            current.relative_to(self.repo_root)
        except (OSError, ValueError) as error:
            raise DocumentNotAllowed("El documento salió del repositorio.") from error
        if current != path:
            raise DocumentNotAllowed("El destino del documento cambió después del arranque.")
        if path.stat().st_size > MAX_DOCUMENT_BYTES:
            raise DocumentNotAllowed("El documento supera el límite de lectura.")
        return path.read_text(encoding="utf-8")


def _handler_for(library: RepositoryLibrary) -> type[BaseHTTPRequestHandler]:
    class GrimoireHandler(BaseHTTPRequestHandler):
        server_version = "NairaliaGrimoire/1.0"

        def _security_headers(self) -> None:
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header(
                "Content-Security-Policy",
                "default-src 'self'; img-src 'self' data:; style-src 'self'; "
                "script-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'",
            )

        def _send_json(self, payload: Any, status: HTTPStatus = HTTPStatus.OK) -> None:
            encoded = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(encoded)))
            self.send_header("Cache-Control", "no-store")
            self._security_headers()
            self.end_headers()
            self.wfile.write(encoded)

        def _send_static(self, relative: str) -> None:
            target = (WEB_ROOT / relative).resolve()
            try:
                target.relative_to(WEB_ROOT.resolve())
            except ValueError:
                self._send_json({"error": "Recurso inválido."}, HTTPStatus.FORBIDDEN)
                return
            if not target.is_file():
                self._send_json({"error": "Recurso inexistente."}, HTTPStatus.NOT_FOUND)
                return
            content = target.read_bytes()
            mime = mimetypes.guess_type(target.name)[0] or "application/octet-stream"
            self._send_content(content, mime)

        def _send_content(self, content: bytes, mime: str) -> None:
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", mime + ("; charset=utf-8" if mime.startswith("text/") else ""))
            self.send_header("Content-Length", str(len(content)))
            self.send_header("Cache-Control", "no-cache")
            self._security_headers()
            self.end_headers()
            self.wfile.write(content)

        def do_GET(self) -> None:  # noqa: N802 - API de BaseHTTPRequestHandler
            request = urlsplit(self.path)
            if request.path == "/cartas":
                self._send_content(render_deck(library).encode("utf-8"), "text/html")
                return
            if request.path == "/api/health":
                self._send_json({"ok": True, "identity": library.catalog_payload()["identity"]})
                return
            if request.path == "/api/catalog":
                self._send_json(library.catalog_payload())
                return
            if request.path == "/api/document":
                requested = parse_qs(request.query).get("path", [""])[0]
                try:
                    content = library.read_document(requested)
                except DocumentNotAllowed as error:
                    self._send_json({"error": str(error)}, HTTPStatus.FORBIDDEN)
                    return
                cards = [
                    {"id": card["id"], "nombre": card["nombre"]}
                    for card, _, _entry in published_cards(library, source_path=requested.replace("\\", "/"),
                                                   source_content=content)
                ]
                self._send_json({"path": requested, "content": content, "cards": cards})
                return
            relative = "index.html" if request.path == "/" else unquote(request.path.lstrip("/"))
            self._send_static(relative)

        def log_message(self, format: str, *args: Any) -> None:
            sys.stderr.write("[grimorio] " + (format % args) + "\n")

    return GrimoireHandler


def create_server(repo_root: Path | str, host: str, port: int) -> ThreadingHTTPServer:
    if host not in LOOPBACK_HOSTS:
        raise ValueError("El Grimorio sólo escucha en loopback.")
    library = RepositoryLibrary(repo_root)
    return ThreadingHTTPServer((host, port), _handler_for(library))


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Visor local del idioma de Nairalia")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--open", action="store_true", help="Abrir el navegador al iniciar")
    parser.add_argument("--check", action="store_true", help="Validar catálogo y terminar")
    parser.add_argument("--export-cartas", type=Path, metavar="ARCHIVO.html",
                        help="Guardar la baraja y sus fuentes en un HTML para abrir sin servidor")
    return parser


def main() -> int:
    args = _parser().parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    library = RepositoryLibrary(args.repo)
    if args.export_cartas:
        page = render_deck(library, standalone=True)
        args.export_cartas.parent.mkdir(parents=True, exist_ok=True)
        args.export_cartas.write_text(page, encoding="utf-8")
        print(args.export_cartas.resolve())
        return 0
    if args.check:
        payload = library.catalog_payload()
        print(json.dumps({"ok": True, "identity": payload["identity"], **payload["stats"]}, ensure_ascii=False))
        return 0
    server = create_server(args.repo, args.host, args.port)
    url = f"http://{args.host}:{server.server_address[1]}"
    print(f"Grimorio de Nairalia: {url}")
    print("Ctrl+C para detenerlo.")
    if args.open:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nGrimorio cerrado.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
