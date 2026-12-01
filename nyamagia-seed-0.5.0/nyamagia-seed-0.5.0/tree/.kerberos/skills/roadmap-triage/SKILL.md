---
name: roadmap-triage
description: reconciliar un roadmap de AngelNaira con el código y Git antes de priorizarlo o retomarlo
triggers: [roadmap, triage, priorizar roadmap, retomar roadmap, estado real, reconciliar pendientes]
tools: [list_files, read_file, search, run, apply_patch]
---

# Triage de roadmaps

## Cuándo usar / cuándo NO

- USAR: al retomar una iniciativa, revisar su estado real, promoverla a foco o detectar documentación desactualizada.
- NO usar: para implementar la `next_task` ya validada; usar `roadmap-execute`.

## Procedimiento

1. Leé `roadmaps/README.md`, `roadmaps/AGENTS.md` y el `README.md` del roadmap elegido con `read_file`.
2. Leé sólo su `next_task` y las fuentes que enlace. No recorras `roadmaps/archive/` ni `pending/` completo.
3. Con `run`, obtené `git status --short --branch`, el `HEAD` y los commits posteriores a `last_verified_commit` para las rutas afectadas.
4. Usá `search`/`read_file` para comprobar cada milestone marcado como hecho, parcial o pendiente contra código, tests y evidencia real.
5. Clasificá diferencias: implementado no registrado, cierre sin evidencia, bloqueo material, decisión humana o trabajo todavía ejecutable.
6. Con `apply_patch`, actualizá metadata, estado verificado, milestones, `now`, `next_gate` y `next_task`. Reducí la cola a un siguiente corte y hasta tres tareas `ready`.
7. Ejecutá `pwsh -NoProfile -File scripts/roadmap.ps1 check` y luego `pwsh -NoProfile -File scripts/roadmap.ps1 index`.

## Verificación

- `run`: `pwsh -NoProfile -File scripts/roadmap.ps1 check` termina con exit code 0.
- `run`: `git diff --check` no reporta errores.
- El roadmap cita un commit existente y su `next_task` apunta a un archivo real.

## Anti-patrones

- ❌ Confiar en banners viejos de `pending/` sin mirar el código.
- ❌ Reabrir un roadmap archivado porque contiene checkboxes históricas.
- ❌ Mantener dos índices manuales o duplicar el mismo estado en `docs/`.
- ❌ Convertir todo el backlog en tareas antes de que el siguiente gate lo necesite.
