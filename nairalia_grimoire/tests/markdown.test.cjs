const test = require("node:test");
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const script = readFileSync(path.join(__dirname, "../web/markdown.js"), "utf8");
const reader = vm.runInNewContext(script + "\nGrimorioMarkdown");

test("una ficha interpreta tabla, lista y énfasis y conserva el código como texto", () => {
  const source = [
    "---", "maturity: observed", "---", "# Mensaje humano", "",
    "| Pieza | Símbolo |", "| --- | --- |", "| **Envío** | `_mi_id_` |", "",
    "1. Mirá la fila", "   antes de enviar.", "2. Seguí el evento.", "",
    "```tsx", "<UserMessage />", "```",
  ].join("\n");
  const html = reader.render(source, () => null);
  assert.doesNotMatch(html, /maturity|<UserMessage/);
  assert.match(html, /<table>.*<strong>Envío<\/strong>.*<code>_mi_id_<\/code>/);
  assert.match(html, /<ol><li>Mirá la fila antes de enviar\.<\/li><li>Seguí el evento\.<\/li><\/ol>/);
  assert.match(html, /<pre><code data-language="tsx">&lt;UserMessage \/&gt;<\/code><\/pre>/);
});

test("el vínculo conserva su sección y sólo se enlaza si la edición ofrece un destino", () => {
  const source = "Ver [**la ficha**](../teselas/pieza.md#origen) y [otra](ausente.md).";
  const html = reader.render(source, (target) => {
    const doc = reader.resolveSource("docs/guia.md", target);
    return doc.path === "teselas/pieza.md" && doc.fragment === "origen" ? "#fuente-pieza" : null;
  });
  assert.match(html, /<a href="#fuente-pieza"><strong>la ficha<\/strong><\/a>/);
  assert.match(html, /<span title="ausente.md">otra<\/span>/);
});
