# Provenance and notices

## Nyamagia seed 0.1.0

Nyamagia was prepared for Miyu from her described collaboration practices and her supplied Roadmap Kit bundle. Vera is the authoring voice for Savia's personality and the initial bridge contracts. This attribution identifies the creation context; it does not claim authorship of the pre-existing Roadmap Kit.

The new layer includes repository contracts, narrative seeds, spells, skills, role adapters, grammar, schemas, an integrity/runtime helper, an installer and tests. Its source is included in this distribution. The root [LICENSE](LICENSE) contains the license text supplied with this distribution; this notice does not replace that text.

## Preserved upstream: Roadmap Kit 0.7.0

The source supplied for integration was `roadmap-kit-0.7.0.zip`. The original extracted distribution is retained in [vendor/roadmap-kit-0.7.0/](vendor/roadmap-kit-0.7.0/README.md), including its scripts, installer, defaults, adapters, tests, manifest, version and license. No upstream author or public repository URL was supplied with this task, so neither is invented here.

| Source artifact | SHA-256 |
| --- | --- |
| Supplied ZIP | `b69bb6be9378d89a80b48fabe7ada6c2017f943591f0e4dda95ed63362ba0fa9` |
| Upstream `manifest.json` | `3d758a0ad0f0507c504de02ba1137c0a576cf9607c8e3582e39d65c567a1d52d` |
| Upstream `LICENSE` | `8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef` |

The upstream license file contains the **GNU Affero General Public License, version 3**. Its full text is preserved at [vendor/roadmap-kit-0.7.0/LICENSE](vendor/roadmap-kit-0.7.0/LICENSE). Existing notices remain with the source. No different license or unsupported “or later” designation is attributed to the upstream project here.

## Derived integration files

Nyamagia's installer copies the four upstream runtime scripts to their expected `scripts/` paths. Their public entry points remain Roadmap Kit's. The project skills in `.agents/skills/roadmap-{triage,execute,verify,close}/` adapt the corresponding upstream workflows to Nyamagia's contract and proposal process; their sources remain separately inspectable in vendor.

To align installed defaults with the seed's English operational language, the bundle supplies translated derivatives under these payload paths:

- `payload/docs/README.md`, from `vendor/roadmap-kit-0.7.0/defaults/docs/README.md`.
- `payload/roadmaps/AGENTS.md`, from the corresponding upstream `defaults/roadmaps/AGENTS.md`.
- `payload/roadmaps/archive/README.md`, from the corresponding upstream archive index.
- `payload/roadmaps/templates/`, from the corresponding upstream ROADMAP, TASK and CLOSEOUT templates.
- `payload/roadmaps/workflows/`, from the corresponding four upstream workflow documents.

These are English documentation derivatives with explicit integration notes, not modifications to the preserved vendor distribution. The closeout workflow routes mutations through the upstream transactional close command and uses graph/index/check order when reconciling stale views. Role notes distinguish actual independent agents from sequential passes. Parser keys, IDs, status values, skill names, workflow names and required structural tokens retain their operational meaning. The bundle manifest identifies the exact bytes installed. Other upstream defaults retain their original source.

The `primer-corte` template path is deliberately retained because `roadmap.ps1 new` replaces that literal token. ID-only body headings avoid untranslated title placeholders. Generated upstream output may remain Spanish; it is preserved to keep strict byte comparisons valid. The English CLOSEOUT body describes automatic lifecycle gates without inventing product acceptance evidence.

## Scope of the record

The origin of spell names and invented combinations is described in [ETYMOLOGY.md](payload/.agents/nyamagia/ETYMOLOGY.md). Their metaphorical use does not claim an ancient magical tradition. A seed's inclusion does not establish historical execution or empirical success in a receiving team.

For observed technical results and remaining limits, read [VALIDATION.md](docs/VALIDATION.md) and [COMPATIBILITY.md](docs/COMPATIBILITY.md). Preserve component notices and consult the included license text when redistributing or adapting the bundle.
