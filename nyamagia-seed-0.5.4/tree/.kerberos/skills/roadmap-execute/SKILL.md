---
name: roadmap-execute
description: implementar la next_task de un roadmap abierto de AngelNaira manteniendo alcance, evidencia y estado sincronizados
triggers: [ejecutar roadmap, implementar next task, continuar roadmap, siguiente corte, tarea de roadmap]
tools: [read_file, search, outline, apply_patch, run]
---

# Ejecutar una tarea de roadmap

## Cuándo usar / cuándo NO

- USAR: cuando `roadmaps/open/<roadmap>/README.md` tiene una `next_task` en estado `ready` o `doing`.
- NO usar: si el estado no fue reconciliado contra `HEAD`; primero usar `roadmap-triage`.

## Procedimiento

1. Leé `roadmaps/AGENTS.md`, el roadmap y únicamente su `next_task` con `read_file`.
2. Cargá la `executor_skill` y las skills de dominio declaradas por la tarea. Si una ruta o premisa cambió desde `last_verified_commit`, detené implementación y volvé a triage.
3. Con `apply_patch`, cambiá la tarea a `doing` antes del primer cambio material. No abras una segunda tarea `doing` en el mismo roadmap.
4. Para bugs o comportamiento verificable, seguí `bug-reproducer` o `test-author`: evidencia roja antes del fix.
5. Implementá sólo el alcance declarado usando `search`/`outline` para copiar patrones existentes y `apply_patch` para cambios locales.
6. Ejecutá todos los comandos de `## Verificación`; después corré el build y las suites proporcionales al riesgo.
7. Completá `## Evidencia de cierre`, actualizá milestone y elegí la nueva `next_task` o un estado `blocked`/`paused`.
8. Actualizá `updated` y `last_verified_commit` cuando exista el commit verificable; antes del commit usá `HEAD` y explicá la evidencia local.
9. Corré `pwsh -NoProfile -File scripts/roadmap.ps1 check`, `pwsh -NoProfile -File scripts/roadmap.ps1 index` y `git diff --check`.

## Verificación

- Los criterios de aceptación están respaldados por comandos ejecutados o evidencia enlazada.
- `pwsh -NoProfile -File scripts/roadmap.ps1 check` devuelve 0.
- `git diff --check` devuelve 0 y no hay cambios fuera del alcance sin explicar.

## Anti-patrones

- ❌ Marcar hecho porque compila sin ejecutar los tests declarados.
- ❌ Ampliar la tarea para “aprovechar” y arreglar backlog vecino.
- ❌ Actualizar sólo código o sólo roadmap; el cambio debe ser atómico.
- ❌ Inventar una nueva convención cuando ya existe una skill de dominio aplicable.
