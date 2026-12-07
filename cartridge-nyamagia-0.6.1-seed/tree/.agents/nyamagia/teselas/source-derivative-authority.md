---
id: TE-SOURCE-DERIVATIVE-AUTHORITY
kind: tesela
maturity: seed
version: 0.1.0
---

# La fuente y el derivado no mandan igual

**Concepto.** Una fuente canónica y sus proyecciones, builds o formatos derivados pueden contener
información parecida sin compartir autoridad. Cambiá la fuente y regenerá el derivado; no dejes que
una edición manual del eco reescriba silenciosamente el origen. Cada derivado declara de qué fuente,
versión y proceso salió, y sólo gana autoridad propia mediante una decisión explícita de
reconciliación o promoción.

**Palanca.** Nombrá por artefacto si es fuente, proyección o entrega; declarale un camino de
regeneración y evitá flujos de vuelta implícitos.

**Qué la encarna acá (lente, no código).** Living Docs conserva Markdown authored y trata
`docs/_generated/catalog.md`, `docs/_generated/structure.md` y las regiones generadas como vistas
reparables desde metadata. En cognición, los streams Eventuous permanecen como auditoría canónica
mientras los índices Qdrant del corpus se reconstruyen como aceleradores descartables. En ambos
casos el derivado sirve, pero no decide qué fue la fuente.

**Nota de transferencia.** En el pack editorial, Markdown es la fuente sugerida y HTML, EPUB,
DOCX y PDF son productos generados por una toolchain declarada. La relación que viaja es la
asimetría de autoridad y regeneración, no Pandoc, Chromium, tamaños de página ni formatos de libro.
Supone que la fuente conserva lo necesario para reconstruir el derivado y que el proceso puede
identificarse. La consecuencia observable es que una corrección semántica toca la fuente, luego
regenera e inspecciona sus vistas; una diferencia sólo presente en el derivado se reporta como
drift o limitación, no se incorpora de vuelta por accidente.

**Límite y falsador.** Una representación deja de ser mero derivado si recibe información humana
legítima que la fuente no puede expresar, si el proceso pierde información necesaria o si el
sistema es deliberadamente bidireccional y ambas réplicas tienen autoridad. En esos casos hay dos
fuentes a reconciliar, no un eco para sobrescribir. Si no puede regenerarse una salida equivalente
desde la fuente declarada, esta tesela clasificó mal la relación.

**Ejemplo local (mazo de instancia).** Para corregir una fila del catálogo de Living Docs se cambia
el frontmatter authored y se regenera el catálogo; no se edita la fila generada a mano.

**Ejemplo genérico (mazo agnóstico).** Se corrige el código fuente y se recompila el binario; un
parche aplicado sólo al ejecutable no se trata como la nueva fuente sin una decisión explícita.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md);
`paired_with` `RE-REVIEWABLE-CHANGE` porque cambiar cuál representación tiene autoridad es una
revisión normativa, no una conveniencia del generador. Procedencia:
`nyamagia-extended-seed-0.1.0`, `tree/.agents/skills/nyamagia-books/SKILL.md` y
`tree/.agents/nyamagia/packs/editorial-books/WORKFLOW.md`, parafraseados y triangulados el
2026-12-04.
