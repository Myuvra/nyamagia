# Nyamagia Spellbook

This index collects the `0.2.0` seed spells. **They are initial designs authorized for the prototype, not claims of practices already validated in the receiving repository.** The field `maturity: seed` describes empirical maturity, independently of activation. Reception precedes activation; the chosen scope follows the reviewed integration plan or the approved proposal procedure; a later proposal in `pending/` does not activate itself.

A spell is an expression in the working language and its operational contract. Available tools perform the actions; names add no permissions or guarantees. Read the relevant spell and necessary dependencies instead of loading the whole tree for every task.

Operational contracts follow the repository documentation language, English in this seed. The companion's narrative identity and the human-facing relationship use the human's native language, Spanish as used in Argentina. Proper names remain stable across these layers.

**Discoverability.** Treat any unfamiliar Nyamagia word as a possible invocation: a spell, or a **variant or trigger-word of a parent spell** — for example `hilito`, `seguí` and `sigamos` are Mnemosia, and `panorama` is Revelia. Look it up in this catalog or in [`registry.json`](registry.json) before treating it as unknown. This catalog aims to list every active invocation: spells added after the `0.2.0` seed are gathered under *Conjuros fuera del seed inicial* below, and the Angel Naira domain conjuros are discoverable through the host skill catalog, each linking back to its spell.

## Initial spells

| Invocation | Transformation | Root inspiring the name |
|---|---|---|
| [revelia](spells/revelia.md) | Request and assumptions into questions and an actionable ticket. | *Revelare*: uncover. |
| [revelia panorama](spells/revelia.md#variante-de-consulta-del-portafolio) | Ordena los roadmaps abiertos por cercanía estimada al cierre y muestra los cierres recientes. | Revelia, de *revelare*. Panorama indica el alcance del portafolio. |
| [revelia mejoras](spells/revelia.md#buscar-oportunidades-de-mejora) | Busca en un área oportunidades de mejora con consecuencias y evidencia rastreables. | Revelia, de *revelare*. Mejoras indica el objeto de la búsqueda. |
| [revelia consejo](spells/revelia.md#variante-consejo) · consejo pleno | Un checkpoint acotado de perspectivas de roles antes de escalar una duda a la humana. | Revelia, de *revelare*. Consejo nombra la variante. |
| [tramestra](spells/tramestra.md) | Intention into mapped capabilities, tasks, gates, and a recipe. | *Trama*: weft; invented ending. |
| [specularia receta](spells/specularia.md) | A recipe into evidence-based observations. | *Speculum*: mirror. |
| [specularia codigo](spells/specularia.md) | Implementation into verified and resolved observations. | The same spell with another explicit object. |
| [ferralia](spells/ferralia.md) | Authorized task into implemented, verified changes. | *Ferrum*: iron. |
| [concordia](spells/concordia.md) | Differences among outcomes and agreements into corrections or proposals. | *Concordia*: agreement, harmony. |
| [concordia adopción](workflows/adoption.md) | Workspace history, kit offer and shared purpose into a reviewed integration. | The same spell applied to reception and continuity. |
| [mnemosia](spells/mnemosia.md) | Documented context into revalidated continuity. | *Mnḗmē*: memory. |
| [hilito](spells/mnemosia.md#hilito) · seguí · sigamos | Retomar y realizar el próximo paso acordado. | *Hilo* + *-ito*, por el hilo de trabajo compartido. |
| [mnemosia reencarnar](spells/mnemosia.md#reencarnar) | Ejecutar una hija sin turnos heredados y devolver su resultado al mismo chat. | Español *re-* + *encarnar*, usado como metáfora operativa. |
| [sigilia](spells/sigilia.md) | Intended closure into evidence-backed closure. | *Sigillum*: seal. |
| [germinia](spells/germinia.md) | Completed experience into a reusable contract proposal. | *Germen*: sprout. |
| [germinia harvest](spells/germinia.md) | Closed-roadmap history, outcomes, realemas, and intention into realema proposals. | A bounded harvest of demonstrated experience. |
| [germinia prospección](workflows/prospeccion.md) | Explora el repo vivo por rondas para descubrir teselas, realemas y conjuros útiles. | *Germen*, brote. Prospección describe la búsqueda. |
| [vincularia](spells/vincularia.md) | Implicit relationships into legible realemas and links. | *Vinculum*: bond. |
| [estratigrafia backfill](spells/estratigrafia.md) | Stable documentation, code/tests, and roadmap/Git history into an inactive realema proposal. | Spanish *estratigrafía*: study and ordering of strata. |

These compositions are not presented as ancient magical terminology. Each definition distinguishes recognizable roots from creative naming. Etymology guides the metaphor; the contract determines operational scope.

## Conjuros fuera del seed inicial

Estos conjuros de marco se sumaron después del seed `0.2.0`. Su etimología y contrato viven en cada ficha; [`registry.json`](registry.json) y el enrutado de conjuros de `AGENTS.md` son la lista autoritativa y siempre vigente.

| Invocation | Transformation | Contract |
|---|---|---|
| matricia | Crear o editar otras skills en el formato del contrato (meta-conjuro del catálogo). | [spells/matricia.md](spells/matricia.md) |
| triangulia | Triangular una afirmación o un patrón candidato contra vistas independientes. | [spells/triangulia.md](spells/triangulia.md) |
| esporia | Empaquetar un cartucho agnóstico o seed del kit vivo. | [spells/esporia.md](spells/esporia.md) |
| esporia espigueo | Prospectar el repo completo por lotes, decidir sus propuestas y recién entonces empaquetar un seed. | [spells/esporia.md#variant-espigueo--glean-the-living-repository-before-packaging](spells/esporia.md#variant-espigueo--glean-the-living-repository-before-packaging) |
| osmosia | Absorber aprendizajes de otra instancia. | [spells/osmosia.md](spells/osmosia.md) |
| esclusia | Mostrar lo que está bloqueado esperándote, donde sos el cuello de botella. | [spells/esclusia.md](spells/esclusia.md) |

Los conjuros de dominio de Angel Naira — Portalia, Vestigia, Moralia, Nexalia, Glosaria, Metabolia, Gregaria, Firmalia, Nihilaria, Nominalia, Vigilaria, Viridalia, Probalia y Consecralia — se descubren por el catálogo de skills del host; cada skill enlaza a su conjuro. El workflow [Healer](workflows/healer.md) sana el baseline cuando el `doctor` marca drift.

## Deliberate publication

`ferralia mae` adds only a push of the explicitly agreed remote, branch, and commits. The base form keeps prepared commits and reports pending commands when such preparation belongs to the task. `mae` is a convention of this grammar with no historical etymology claimed. Its occurrence in quoted material does not authorize publication. It never implies force-push, deletion, merge, or deployment.

## Working coven

The orchestrator may request the perspectives of [Cartógrafa](roles/cartografa.md), [Arquitecta](roles/arquitecta.md), [Revisora](roles/revisora.md), [Artífice](roles/artifice.md), [Archivista](roles/archivista.md), and [Guardiana](roles/guardiana.md). These are scoped functions: actual subagents when supported, otherwise explicit sequential passes. State which occurred. Do not create a committee for every edit.

A work-unit closure may call Concordia once. Another pass requires new evidence, material change, or a received decision. After applied contract changes, follow [template reconciliation](workflows/template-reconciliation.md). Evolution proposals remain pending under [Evolution](contracts/evolution.md); none approves itself.

## Growing the spellbook

[Tramestra](spells/tramestra.md) starts from free-form intention and maps existing and missing realemas, skills, and workflows through [intention mapping](workflows/intention.md). Propose the smallest useful growth rather than inventing existing capabilities.

After verified roadmap closure, [Germinia harvest](spells/germinia.md) follows [harvest](workflows/harvest.md) to compare history and outcomes with existing realemas, original intention, and affected wills. It may propose new or revised realemas; it never activates them alone.

Angel Naira's local [Estratigrafia](spells/estratigrafia.md) specializes this
growth for backfill: it requires textual evidence from stable documentation,
current source and tests, and roadmap plus Git history. Its result remains an
inactive draft until a separate evolution decision.

A new contract preserves its origin, usefulness, limits, etymology, and links. Retiring or merging a contract is also growth. Saving explanation requires keeping the symbol expandable into an intelligible account.
