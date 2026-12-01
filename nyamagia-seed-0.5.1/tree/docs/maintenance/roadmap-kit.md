---
id: DOC-MAINT-ROADMAP-KIT
title: Roadmap Kit portable
kind: how-to
area: maintenance
status: current
owner: project
order: 20
source_paths: tools/roadmap-kit/**, scripts/roadmap.ps1, scripts/roadmap-profile.ps1, scripts/docs.ps1, scripts/roadmap-kit-config.psm1, Dockerfile.angelnaira-sandbox, src/AngelNaira.Infrastructure/CodeWorkspace/Roadmaps/**, src/AngelNaira.Pipeline/CodeWorkspace/RoadmapTaskRuntime.cs, src/AngelNaira.Api/Controllers/RoadmapKitController.cs, src/AngelNaira.Api/Controllers/RoadmapPortfolioController.cs, src/AngelNaira.Api/Controllers/RoadmapRunsController.cs
roadmaps: RM-014, RM-015, RM-021, RM-022
last_verified_commit: self
summary: Build reproducible, ciclo de agentes, instalación conservadora y perfiles con procedencia
diagram_mode: none
---

# Roadmap Kit portable

El kit empaqueta el runtime probado de roadmaps y Living Docs en un ZIP local versionado. El bundle `0.7.0` funciona con PowerShell 7 y Git, no requiere servicios externos y separa cuatro superficies:

- `core`: scripts administrados por hash;
- `defaults`: contratos y shells creados sólo cuando el receptor no tiene uno propio;
- `adapter-agents`: skills de roadmap compartidas por hosts compatibles;
- `adapter-codex`: sólo el fragmento opt-in, sin edición automática de `AGENTS.md`.

## Construir y verificar

Desde la raíz del repo:

```powershell
pwsh -NoProfile -File tools/roadmap-kit/test-kit.ps1
pwsh -NoProfile -File tools/roadmap-kit/build.ps1 -Output artifacts/roadmap-kit
```

El build produce `roadmap-kit-0.7.0.zip` y `roadmap-kit-0.7.0.zip.sha256`. `artifacts/` está ignorado por Git. La allowlist está en `tools/roadmap-kit/source-manifest.json`: un archivo nuevo no entra al bundle por descubrimiento implícito.

Para las mismas fuentes y versión, el builder normaliza texto a UTF-8 sin BOM/LF, ordena paths, fija timestamps/atributos ZIP y usa entradas sin compresión. Dos ejecuciones deben dejar ZIP y SHA-256 byte-idénticos.

El recorrido del staging usa `-Force` para incluir defaults ocultos como `.roadmap-kit/` también en Unix. Después de cerrar `ZipArchive`, el builder normaliza a `0` el byte de sistema creador de cada entrada del central directory: .NET usa `0` en Windows y `3` en Unix aunque el payload sea idéntico. La normalización recorre EOCD y longitudes declaradas, no firmas accidentales dentro de archivos.

### Matriz histórica de portabilidad

El smoke de `0.4.0` del 2026-11-17 ejecutó exactamente la misma suite y comparó el artefacto final:

| Entorno | PowerShell | Git | Resultado |
|---|---:|---:|---|
| Windows `10.0.26300` amd64 | `7.6.9` | `2.52.0.windows.1` | suite completa verde |
| Ubuntu `24.04.4` amd64, imagen `sha256:a39db14e…5eaa8ef` | `7.6.4` | `2.43.0` | suite completa verde |

Dos builds por plataforma y la comparación cruzada produjeron el mismo ZIP `0.4.0`, SHA-256 `75a8aa0af28a8dbe0ed91a1f7600f5221f1585dbe31f5974cc551e2988095b69`. `0.7.0` conserva esa suite, portfolio/resume JSON y agrega migración legacy con tests portables; su smoke Linux debe registrarse antes de publicar el artefacto fuera del sandbox de Angel Naira.

## Plan e instalación

Después de extraer el ZIP, ejecutar desde cualquier ubicación indicando la raíz Git receptora:

```powershell
pwsh -NoProfile -File path/al/bundle/roadmap-kit/install.ps1 plan -RepoRoot path/al/repo
pwsh -NoProfile -File path/al/bundle/roadmap-kit/install.ps1 install -RepoRoot path/al/repo
pwsh -NoProfile -File path/al/bundle/roadmap-kit/install.ps1 doctor -RepoRoot path/al/repo
```

`install -DryRun` equivale a `plan`. Ambos calculan `CREATE`, `NOOP`, `UPDATE`, `PRESERVE` o `CONFLICT` sin escribir. Cualquier conflicto aborta `install` antes del primer cambio.

### Inspección JSON

`plan` y `doctor` aceptan `-OutputFormat json`. La salida contiene `schemaVersion`, comando, estado, versiones bundled/installed, adapter, acción aplicable, items, conflictos, problemas y `planFingerprint`. Los estados son `unsupported`, `absent`, `ready`, `upgrade` y `conflict`; stdout contiene un único objeto JSON para que un host no tenga que parsear texto humano.

```powershell
pwsh -NoProfile -File path/al/bundle/roadmap-kit/install.ps1 doctor `
  -RepoRoot path/al/repo -Adapter miyuagents -OutputFormat json
```

La inspección es read-only. `planFingerprint` cubre versión, versión instalada, adapter e items ordenados;
Angel Naira lo usa como comprobante efímero para confirmar un apply sin confiar en estado guardado por el browser.

El runtime administrado también ofrece proyecciones read-only, con stdout compuesto por un único JSON:

```powershell
pwsh -NoProfile -File scripts/roadmap.ps1 portfolio -RepoRoot path/al/repo -OutputFormat json
pwsh -NoProfile -File scripts/roadmap.ps1 resume -RepoRoot path/al/repo -Roadmap RM-101 -OutputFormat json
```

`portfolio` devuelve schema `1`, metadata de todos los roadmaps abiertos, su `next_task` y una elegibilidad
calculada desde los estados canónicos. `resume` devuelve el mismo resumen más el orden de lectura mínimo. No
incluyen paths absolutos ni contenido libre de archivos, ejecutan los checks existentes y no escriben índices,
estado o documentación.

Un cambio de versión exige `upgrade`; `install` lo rechaza incluso si el plan sería aplicable:

```powershell
pwsh -NoProfile -File path/al/nuevo-bundle/roadmap-kit/install.ps1 plan -RepoRoot path/al/repo
pwsh -NoProfile -File path/al/nuevo-bundle/roadmap-kit/install.ps1 upgrade -RepoRoot path/al/repo
```

`upgrade` compara el hash actual con el hash registrado por la versión anterior. Actualiza managed intactos, crea entradas nuevas y preserva todo `seed/fragment`. Un managed retirado se elimina sólo si sigue intacto; si fue editado, se informa como `PRESERVE-RETIRED`, se retira del state nuevo y queda bajo propiedad del receptor.

La instalación opt-in de adapters es:

```powershell
pwsh -NoProfile -File path/al/bundle/roadmap-kit/install.ps1 install -RepoRoot path/al/repo -Adapter codex
pwsh -NoProfile -File path/al/bundle/roadmap-kit/install.ps1 install -RepoRoot path/al/repo -Adapter miyuagents
```

Con `none`, el core no crea `.kerberos/`. En el árbol posterior a `0.7.0`, ambos
adapters siembran las mismas siete skills efectivas: `conventions-extractor`,
`roadmap-triage`, `roadmap-execute`, `roadmap-verify`, `doc-sync`, `skill-author` y
`roadmap-close`. Codex y MiyuAgents reciben contratos separados bajo
`.roadmap-kit/adapters/<host>/AGENTS.fragment.md`; ninguno edita instrucciones raíz
ni reemplaza una colisión.

### Handbook y modelo de conocimiento

El bundle incluye `HANDBOOK.md` y lo instala como `.roadmap-kit/HANDBOOK.md`. Allí se
define el ciclo conventions → triage → execute → verify → docs → author skill →
close, las autoridades de `roadmaps/`, `docs/`, skills y Git, las stop conditions y
los tiers Certified/Compatible/Experimental/Unsupported.

Base portable, perfil, copia integral y skill efectiva son piezas distintas. Una
base es completa para el tier genérico Compatible, pero no equivale al oráculo local:
la especialización requiere evidencia, operaciones, diff aprobado y lock, o selecciona
la copia integral si el delta no es expresable. El perfil de referencia declara
`AGPL-3.0-only`, repositorio y commit; su `LICENSE` cubre las copias integrales y su
digest se valida antes de planificar.

Para especializar sin adopción implícita, el orden soportado es instalar core con
`-Adapter none`, aplicar el perfil revisado y agregar después el adapter. Las entradas
`fragment` preservan los targets `derived` y completan las skills de gobernanza. Si
el adapter activó primero una base genérica, `roadmap-profile.ps1 plan` reporta la
colisión y no escribe.

Codex y MiyuAgents comparten paths y digests en la suite, pero siguen siendo
candidatos al tier Certified de `0.8.0`: la certificación sólo se publica después del
round-trip y de los smokes Windows/Ubuntu de RM-022.

### Perfiles de skills en el árbol posterior a 0.7.0

El source tree de RM-022 agrega `scripts/roadmap-profile.ps1` y assets inactivos en
`.roadmap-kit/p/`. No cambia `VERSION` ni afirma que el ZIP histórico `0.7.0` tenga
esta capacidad: el release objetivo sigue siendo `0.8.0`.

El compositor mantiene `plan` read-only y agrega apply con review explícito:

```powershell
pwsh -NoProfile -File scripts/roadmap-profile.ps1 plan -RepoRoot . `
  -AssetsRoot .roadmap-kit/p `
  -Profile reference/angel-naira/profile.json -OutputFormat json
```

El plan valida `roadmap-kit.repo-profile/v1`, contratos de cláusulas con IDs estables,
digests canónicos LF de bases/evidencias/copias y procedencia de cada operación.
Devuelve tres renders con diff, digest y fingerprint determinista, pero no escribe
`.kerberos/skills/`, lock ni review. Apply acepta únicamente el fingerprint vigente:

```powershell
pwsh -NoProfile -File scripts/roadmap-profile.ps1 apply -RepoRoot . `
  -AssetsRoot .roadmap-kit/p -Profile reference/angel-naira/profile.json `
  -ApprovedPlanFingerprint <sha256> -Reviewer <identidad> `
  -ReviewedAt <fecha-iso-8601> -OutputFormat json
```

El runtime vuelve a validar todos los inputs y el target actual, escribe UTF-8 sin
BOM/LF, materializa targets y `.roadmap-kit/profile-lock.json` como una transacción y
restaura ambos byte a byte ante una falla. El lock cumple
`roadmap-kit.profile-lock/v1`, registra digests de kit/base/contrato/perfil/evidencia,
review y host compatible, y asigna policy `derived`; esa policy no forma parte del
manifest de instalación. Para una selección `full-copy`, el plan y el lock registran
además repositorio, commit y path de origen, SPDX y digest del notice de licencia,
digest de la copia, evidencia y motivo de selección.

Una skill preexistente produce conflicto de adopción, incluso si sus bytes ya
coinciden. Un target derivado editado, un fingerprint anterior o evidencia/base/anchor
stale también bloquean antes de escribir. Re-render y rebase son un nuevo ciclo
`plan → review → apply`; no existe merge editorial implícito.

`doc-sync` y `skill-author` demuestran patches estructurados; `conventions-extractor`
selecciona explícitamente `full-copy` porque su combinación actual de tools, rutas y
protocolo todavía no tiene equivalencia demostrada. Las tres copias integrales se
conservan después de normalización portable. Bases y copias quedan versionadas lado a
lado bajo `.roadmap-kit/p/`, fuera del root activo; sólo una skill efectiva por nombre
se materializa bajo `.kerberos/skills/`. Evidencia stale, paths que escapan de su root,
operaciones sin evidencia, licencia stale y contenido con forma de credencial se
rechazan antes de producir un plan `ready`.

El uninstall del perfil es independiente de `uninstall-runtime`: `uninstall-plan`
calcula otro fingerprint y `uninstall-profile` retira sólo targets derived intactos.
Si uno fue modificado preserva todos los targets y el lock; al completar deja el
receipt de review bajo `.roadmap-kit/profile-receipts/`. Bases y copias integrales
authored o modificadas no se recorren como contenido a borrar, y el receipt conserva
la procedencia y el motivo de cada selección `full-copy` retirada del root activo.

La matriz portable prueba además el salto sintético `0.7.0 → 0.8.0`: el compositor y
los assets de perfil se agregan sin reemplazar seeds, fragments editados ni skills
preexistentes; un managed modificado conserva el comportamiento fail-closed de
`0.7.0`. `VERSION` permanece en `0.7.0` hasta la tarea de publicación de RM-022.

El builder permite identidad del origen sólo bajo
`profiles/reference/angel-naira/` y en las entradas correspondientes del manifest,
con componente `reference-profile-angel-naira`. Cualquier aparición fuera de esa
allowlist o cualquier path absoluto continúa fallando el build.

### Capacidad dentro de Angel Naira

La imagen productiva `Dockerfile.angelnaira-sandbox` construye el ZIP reproducible, copia PowerShell 7 y extrae el bundle exacto bajo `/opt/roadmap-kit/0.7.0/roadmap-kit`. No descarga herramientas en runtime y conserva uid 1000, rootfs read-only y red `none`.

Con `CodeWorkspace:RoadmapModeEnabled=true`, `GET api/code-workspace/{workspaceId}/roadmap-kit` ejecuta exclusivamente `doctor` dentro de `/workspace` con el adapter `miyuagents`. El browser aporta sólo `workspaceId`: bundle path, comando, adapter, raíz, timeout y límite de salida son server-side. El endpoint devuelve el contrato tipado o distingue feature apagada/workspace ausente/runtime no disponible; inspeccionar nunca instala ni actualiza archivos.

Después de mostrar ese preview, el cliente puede confirmar únicamente la acción propuesta:

```http
POST /api/code-workspace/{workspaceId}/roadmap-kit/apply
Content-Type: application/json

{
  "action": "install",
  "planFingerprint": "<sha256 devuelto por el preview>"
}
```

`action` sólo admite `install|upgrade`. Inmediatamente antes de escribir, el backend serializa applies
por workspace, vuelve a ejecutar `plan` dentro del sandbox y compara el fingerprint. Un cambio devuelve
`409 roadmap-kit-plan-stale` con el preview vigente; una acción distinta de la propuesta también devuelve
`409`. El comando, `/workspace`, el adapter `miyuagents` y el bundle continúan fijados por el servidor.

Después del apply, el servicio exige que `doctor` termine en `ready` e invalida el cache de `SkillCatalog`.
El éxito devuelve la acción y la capacidad final. Un fallo del instalador o del doctor devuelve `422` con
un diagnóstico textual acotado; runtime ausente, timeout o JSON incompatible devuelven `503`. El journal
del kit conserva el rollback de los paths tocados. Repetir un fingerprint consumido vuelve a ser stale y
no ejecuta una segunda mutación.

Con el kit `ready`, `GET api/code-workspace/{workspaceId}/roadmaps?chatId=…` ejecuta `portfolio` desde el
bundle fijado y combina esa vista fresca con un único puntero `RoadmapId` del vínculo chat↔workspace. `PUT
.../roadmaps/selection` sólo acepta un ID presente y elegible en el portfolio recién leído. Un roadmap cerrado,
eliminado o pausado se reporta como `missing|ineligible`; nunca se reemplaza automáticamente. La selección no
crea sesiones, no ejecuta `next_task` y no duplica backlog ni metadata repo-native en Postgres.

`POST api/code-workspace/{workspaceId}/roadmap-runs` ejecuta únicamente el puntero seleccionado. El body admite
`chatId`, `roadmapId` y steering opcional; task ID, paths, comandos, workflow y skill roots se resuelven en el
servidor. La preparación vuelve a consultar `portfolio`/`resume`, carga cada documento de `readOrder` y resuelve
`executorSkill`/`verificationSkills` contra los `paths.skillRoots` configurados, con límites por archivo y por
paquete. Sólo después toma el slot exclusivo del workspace y crea una sesión durable `roadmap` con `RoadmapId`.
MiyuAgents ejecuta el contrato `roadmap-task@1` como `load-context → execute` y vuelve a comprobar la identidad
antes de permitir que el loop productivo edite.

## Configuración portable

`.roadmap-kit/config.json` usa schema `1` y policy `seed`: la instalación crea el default sólo si falta y, desde entonces, el archivo pertenece al repo receptor. `roadmap.ps1` y `docs.ps1` lo leen mediante el loader administrado `scripts/roadmap-kit-config.psm1`.

| Sección | Efecto operativo |
|---|---|
| `paths` | roots de roadmaps/docs y lista ordenada de skill roots |
| `roadmaps.idPattern`, `taskIdPattern` | regex de IDs aceptadas |
| `statuses`, `taskStatuses`, `priorities`, `lanes` | enums y orden de presentación |
| `wip.activeByLane` | máximo de roadmaps `active` para cada lane declarado |
| `wip.readyTasksPerRoadmap` | máximo de tareas `ready` por roadmap |
| `docs.legacyBaseline` | inventario legacy, siempre bajo el docs root configurado |
| `docs.kinds`, `docs.statuses` | taxonomía aceptada; debe conservar `generated` y `current` |
| `requirements` | versiones mínimas declaradas de PowerShell y Git en formato `x.y.z` |

Los paths son relativos al repositorio, portables con `/` y no admiten segmentos vacíos, `.`, `..`, backslashes ni drives. La validación es estricta: rechaza campos desconocidos, regex inválidas, listas vacías o duplicadas, límites negativos y referencias a lanes inexistentes. Una config inválida o incompatible aborta antes de escribir índices o grafos.

`doctor` exige el archivo en una instalación y reporta config ausente, inválida o con otro `schemaVersion`. Para dogfooding, el repo fuente puede no tener `.roadmap-kit/config.json`: los scripts usan un fallback incorporado idéntico al default sembrado; ese fallback no vuelve opcional la config en repos instalados.

## Lifecycle de un roadmap

`roadmap.ps1 new` crea un roadmap y su primera tarea `ready` desde `templates/ROADMAP.md` y `templates/TASK.md` bajo el root configurado. La interfaz es explícita y no interactiva:

```powershell
pwsh -NoProfile -File scripts/roadmap.ps1 new -RepoRoot path/al/repo `
  -Roadmap RM-101 -RoadmapSlug primera-feature -Title "Primera feature" `
  -Priority P2 -Lane feature -Now "Entregar el primer corte" -NextGate "Smoke verde" `
  -Task RM-101-T01 -TaskSlug primer-corte -TaskTitle "Implementar primer corte" `
  -DocsImpact create:DOC-FIRST `
  -DocsTargets DOC-FIRST=docs/features/primera-feature.md
```

El comando valida antes de escribir IDs, relación tarea-roadmap, slugs portables, enums, workflow, skills y metadata documental. La carpeta se prepara fuera del destino y se publica junto con el índice bajo rollback: una colisión o un check fallido no deja un roadmap parcial.
Las skills declaradas deben existir en algún `skillRoots`; el adapter Codex provee los defaults del ejemplo, pero un receptor puede usar sus propias skills y nombres mediante los parámetros explícitos.

Después se trabaja con las operaciones normales:

```powershell
pwsh -NoProfile -File scripts/roadmap.ps1 resume -RepoRoot path/al/repo -Roadmap RM-101
pwsh -NoProfile -File scripts/docs.ps1 promote -RepoRoot path/al/repo -Roadmap RM-101 -Task RM-101-T01 -Apply
pwsh -NoProfile -File scripts/docs.ps1 graph -RepoRoot path/al/repo
pwsh -NoProfile -File scripts/docs.ps1 index -RepoRoot path/al/repo
```

El cierre exige que todas las tareas estén `done`, `next_task` sea `none`, el commit exista y cada path de documentación viva bajo el docs root. No decide por el usuario que una tarea terminó ni acepta scaffolds como documentación estable:

```powershell
pwsh -NoProfile -File scripts/roadmap.ps1 close -RepoRoot path/al/repo -Roadmap RM-101 `
  -ClosedDate 2026-11-17 -ClosingCommit HEAD `
  -Documentation docs/features/primera-feature.md
```

`close` renderiza `CLOSEOUT.md`, ejecuta el gate de Living Docs, mueve la carpeta a `archive/<año>/`, agrega exactamente una fila histórica y regenera el índice abierto. Closeout, movimiento e índices forman una transacción con rollback; una segunda ejecución sobre el ID ya archivado valida el portafolio y termina como no-op.

## Ownership y recuperación

Cada entrada de `manifest.json` tiene SHA-256 y una policy:

- `managed`: el kit crea y registra el runtime; sólo puede actualizarlo si el archivo todavía coincide con el hash instalado;
- `seed`: se crea si falta y luego pertenece al repo receptor;
- `fragment`: se crea únicamente bajo opt-in y cualquier path existente se preserva.

`.roadmap-kit/state.json` registra versión y hashes de `managed`; no guarda roadmaps, docs, prompts ni secretos. Reinstalar la misma versión con el mismo adapter es un no-op byte a byte.

En schema 1 únicamente `scripts/**` puede declararse `managed`. El builder y el instalador rechazan `.git/**`, `AGENTS.md`, `.roadmap-kit/state.json` como target de manifest y estados con managed fuera del runtime. Esto evita que un state adulterado habilite borrados de documentación o instrucciones del receptor.

El apply prepara todos los bytes fuera del repo, verifica hashes y mantiene un journal con backups de los paths que modifica. Ante un fallo restaura los archivos existentes y retira sólo los archivos nuevos de esa ejecución. La suite inyecta fallos durante instalación, upgrade y desinstalación y comprueba que el árbol vuelve al digest anterior.

El instalador rechaza paths absolutos, `..`, destinos fuera de la raíz Git y recorridos mediante symlink/reparse point. No usa red, no ejecuta comandos declarados por el manifest y no elimina directorios recursivamente.

## Desinstalar el runtime

Primero revisar el plan y luego aplicar:

```powershell
pwsh -NoProfile -File path/al/bundle/roadmap-kit/install.ps1 uninstall-runtime -RepoRoot path/al/repo -DryRun
pwsh -NoProfile -File path/al/bundle/roadmap-kit/install.ps1 uninstall-runtime -RepoRoot path/al/repo
```

`uninstall-runtime` elimina sólo managed que todavía coinciden con su hash y después retira el state. Un managed modificado queda como `PRESERVE-MODIFIED`; config, defaults, fragmentos, skills, roadmaps y docs nunca se recorren como contenido a borrar. Sin state, repetir el comando es un no-op.

## Límites de `0.7.0`

- Implementa `plan`, `install`, `upgrade`, `doctor` y `uninstall-runtime`; los conflictos requieren intervención explícita.
- La API de Angel Naira inspecciona, permite `install|upgrade` confirmados, selecciona un roadmap durable y ejecuta el happy path de una `next_task`. Verify/reconcile y restart seguro pertenecen al siguiente corte de RM-015.
- La config controla roots, IDs, estados, prioridades, lanes, WIP, skill roots y taxonomía documental; no es un sistema de plugins ni admite YAML.
- La matriz verificada cubre Windows y Ubuntu amd64; otras distribuciones, arquitecturas y PowerShell 5 no están declaradas.
- El lifecycle automatiza estructura y gates, pero no redacta la documentación estable ni marca tareas como `done`: esas decisiones siguen perteneciendo al proyecto receptor.
- `docs migrate` y `scripts/test-docs.ps1` forman parte del core managed. El modo individual y el schema `roadmap-kit.docs-migration/v1` por lote preservan cuerpos y revierten el conjunto ante fallos; no infieren vigencia, ownership, fuentes ni fusiones editoriales.
