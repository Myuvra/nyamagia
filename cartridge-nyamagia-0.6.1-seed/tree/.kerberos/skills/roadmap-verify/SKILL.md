---
name: roadmap-verify
description: revisar independientemente si una tarea o gate de roadmap de AngelNaira está realmente cerrado
triggers: [verificar roadmap, revisar gate, aceptar tarea, cierre de milestone, evidencia de roadmap]
tools: [read_file, search, run, apply_patch]
---

# Verificar una tarea o gate

## Cuándo usar / cuándo NO

- USAR: después de implementar una tarea, antes de cerrar un milestone o antes de archivar un roadmap.
- NO usar: como sustituto de la implementación; la revisión independiente no arregla silenciosamente el código.

## Procedimiento

1. Leé el roadmap, la tarea, sus criterios y evidencia. No tomes el resumen del implementador como prueba.
2. Con `run`, inspeccioná el diff y el estado de Git; con `search`/`read_file`, trazá cada criterio al código o artefacto exacto.
3. Reejecutá los comandos focales y al menos el build/suite de borde declarados. Para smokes manuales, exigí artefacto reproducible o registrá la limitación.
4. Buscá regresiones de invariantes, flags apagados, caminos alternativos y documentación que todavía contradiga el resultado.
5. Emití una decisión: aceptar, devolver a `ready` con diferencia concreta o marcar `blocked` con condición externa.
6. Sólo si aceptás, usá `apply_patch` para registrar evidencia y cerrar milestone/tarea; luego ejecutá `scripts/roadmap.ps1 check` e `index`.

## Verificación

- Cada checkbox aceptado tiene un comando, test, smoke, archivo o commit que lo sostiene.
- `run`: `pwsh -NoProfile -File scripts/roadmap.ps1 check` y `git diff --check` devuelven 0.
- Los fallos preexistentes se distinguen de los introducidos y no se ocultan.

## Anti-patrones

- ❌ “LGTM” basado sólo en prosa.
- ❌ Aceptar un happy path cuando el criterio incluye aislamiento, rollback o multi-gateway.
- ❌ Reescribir criterios después de ver un resultado fallido.
- ❌ Cerrar un roadmap dejando deuda material sin dueño.
