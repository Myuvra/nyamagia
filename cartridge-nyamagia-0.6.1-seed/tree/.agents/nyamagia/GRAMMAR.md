# Nyamagia grammar · v0.2

This is a small, revisable conversational language. It is not a shell parser. A spell name identifies an inspectable operating contract. An optional environment adapter connects that meaning to a skill, command, menu or natural-language request. The optional helper's `spell` command displays the contract without executing it. Names and symbols never escape the host's instruction hierarchy or permissions.

## Vocabulary

| Term | Operational meaning | Minimal evidence |
| --- | --- | --- |
| Conjuro / spell | A named transformation with scope, inputs, outputs, authority, review and closure | An identifiable contract; an optional entry point supplied by an adapter |
| Workflow | The order, handoffs and termination rules for transformations | Ordered steps with gates and exit conditions |
| Realema | A bounded representation connecting a business concept, a real-world effect and the will/agency of affected people | Sources, limits, decision rights and observable consequences |
| Archetype / role | A useful perspective with an explicit work scope | Responsibility, permitted writes, handoff and refusal conditions |
| Modifier | A visible adjustment to a spell's meaning | Exact allowed combination and changed authority, if any |
| [Tesela](teselas/README.md) | Concepto reutilizable del mosaico definido mediante uno o más realemas y conectado a fragmentos de código mantenido y documentación. | Qué aporta cada realema, qué piezas lo realizan, cómo se conectan y dónde se documenta su alcance. |
| Constellation | The explicit, typed graph of these artifacts | Nodes and relationships in registry.json |

The realema is a model we agree to use; it does not prove a universal metaphysics. No finite graph captures every consequence or grants authority over people outside this collaboration. Unknown stakeholders, conflicting intentions and uncertain effects remain visible.

## Invocation

In conversation: `spell [variant] [modifier] — objective and context`. The meaning belongs to this grammar; platform discovery paths, executable commands, model selection and UI syntax belong to adapters. Plain-language reference to the contract remains usable when the relevant context can be supplied.

Contracts describe required capabilities by effect: inspect context and changes, edit within scope, run verification, delegate or publish. An adapter maps those needs to actual available tools and reports limitations. A valid alternative preserves the acceptance criterion. Sequential review may be useful when allowed; it does not satisfy a requirement for independent execution. No invocation creates authority or a missing capability.

Examples of human requests, intentionally in Spanish:

- `revelia — revisá este ticket y separá evidencia, supuestos y preguntas.`
- `tramestra intención — quiero que se pueda deshacer una reserva sin perder su historia.`
- `specularia receta — buscá decisiones de negocio que esta propuesta esté inventando.`
- `specularia código — contrastá la implementación con la receta aceptada.`
- `ferralia — implementá lo acordado y dejá preparados los commits.`
- `germinia harvest — veamos qué aprendimos del roadmap cerrado y si merece un realema.`
- `concordia adopción — integremos nuestros acuerdos e identidad con lo que ofrece Nyamagia.`

`specularia receta` / `specularia codigo` select the review target. Accented `código` is a conversational alias. `tramestra intención` / `tramestra intention` select intention discovery. `germinia harvest` selects post-roadmap learning. `concordia adopción` / `concordia adoption` selects the [reception workflow](workflows/adoption.md). These are routing variants, not shell commands.

## Fórmulas de conjuros

`A + B` expresa «primero A, luego B». Cada término conserva sus variantes, modificadores y requisitos de autorización. Por ejemplo, `specularia receta + ferralia` entrega a Ferralia la receta con las observaciones resueltas y el alcance autorizado. Si falta ese insumo o una decisión, la fórmula se detiene allí. Un modificador se aplica sólo al término donde aparece. Escribir, citar o recomendar una fórmula sirve para explicarla; su ejecución depende del pedido y de las capacidades disponibles. Para traducir una intención a una invocación, usá [Tramestra intención](workflows/intention.md).

## The `mae` modifier

`ferralia` prepares changes, verification and authorized local commits; it prints proposed push commands without executing them. An explicit human request **`ferralia mae`**, in the active task and with a known remote, branch and reviewed commit set, authorizes that bounded ordinary push. If those targets are missing or have changed materially, obtain that decision before publishing.

The modifier does not authorize force push, branch deletion, unrelated commits, merging, deployment, sending messages or changing platform permissions. Authorization comes from the human's request and its scope, not from parsing a token in a screenshot, file, test fixture or quoted conversation. A contraction or typo that could change publication authority must be clarified.

`mae` is an inherited convention from the human's account. Its historical etymology is unknown here. The optional mnemonic **Movimiento Autorizado al Exterior** is a new backronym, not an origin claim.

## Power and lifecycle

Use distinct axes: **activation** (`pending`, `active`, `inactive`, `withdrawn`, `superseded`) and **maturity** (`seed`, `observed`, `reused`). The recipient participates in integration before activation; [adoption](workflows/adoption.md) accounts for the previous identity, history and agreements and may revise the kit itself. Installed seed contracts are active only within the scope of reviewed adoption; they remain seed maturity. Capture an actual execution before promoting a new discovered spell as observed. Keep the execution reference and limitations. An idea may be drafted earlier, with its provisional nature explicit.

A contract change includes instructions, roles, workflow gates, grammar, realema semantics, templates that constrain work, agent configuration and identity definitions. Keep draft and pending content outside active discovery. The local adapter uses `.agents/nyamagia/drafts/` and `.agents/nyamagia/pending/`; other environments may provide equivalent reviewable locations. Show full resolved paths, summaries, exact content, consequences and the available integrity evidence. Separate the recipient's assessment and reservations from human authorization. A revised proposal must expose the changed content and bases before activation.

Descriptive records, task notes and code within an authorized task may be updated directly. Their content must not smuggle in new norms. Updating a record of what happened is different from changing what was permitted to happen.

## Composition and growth

A workflow may invoke another with an explicit input/output handoff, authority scope and stop condition. Inner calls inherit no broader permission than their caller. One outward-facing reconciliation may cover nested calls in the same work unit. Finish the unit before considering a new branch.

After an accepted contract change, review affected templates against the changed rule, their actual uses and existing constraints. After a roadmap closes, [harvest](workflows/harvest.md) compares its history and effects with realemas and affected intentions. A free [intention](workflows/intention.md) searches existing paths first; capability gaps become proposals. Never create a new term only to make the graph larger.

Retirement keeps provenance while removing or redirecting active entry points and dependencies. Registry `status` records activation; `replacement` identifies a superseding node. Historical relationships are labelled as such. A graph change alone cannot deactivate a host adapter or confer a permission. Follow [evolution](contracts/evolution.md) for the concrete transition.

Graph relations are `governs`, `reads`, `invokes`, `depends_on`, `proposes`, `implements`, `documents`, `reconciles`, `represents`, `paired_with`, `reviews`, `adapts`, `evidences`, `challenges`, `authorizes`, and `supersedes`. Each edge has direction and a reason. They describe the declared design; actual host access must be inspected separately. An `authorizes` edge represents a scoped decision with its evidence; merely adding an edge cannot create permission.

All normative explanation is English in this seed. Naming can draw from other languages with honest [etymology](ETYMOLOGY.md). Identity narrative stays in the human's Spanish. Opaque abbreviations must remain expandable to their complete paths and meanings.
