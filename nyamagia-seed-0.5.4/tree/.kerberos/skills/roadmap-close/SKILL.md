---
name: roadmap-close
description: retirar un roadmap terminado del contexto activo y convertir su resultado en documentación estable de AngelNaira
triggers: [cerrar roadmap, archivar roadmap, closeout, roadmap terminado, promover a docs]
tools: [read_file, search, apply_patch, run]
---

# Cerrar y archivar un roadmap

## Cuándo usar / cuándo NO

- USAR: cuando todos los gates y la condición de cierre tienen evidencia verificada.
- NO usar: para pausar, cancelar temporalmente o esconder trabajo incompleto.

## Procedimiento

1. Aplicá `roadmap-verify` al gate final y registrá el commit de cierre.
2. Leé `roadmaps/workflows/roadmap-closeout.md` y `roadmaps/templates/CLOSEOUT.md`.
3. Con `search`/`read_file`, reconciliá `docs/` para que describa el comportamiento as-built. Usá `doc-sync` cuando corresponda.
4. Convertí deuda no bloqueante en una tarea de otro roadmap; si es material para la condición de cierre, no archives.
5. Creá `CLOSEOUT.md`, conservá enlaces a evidencia y mové la carpeta a `roadmaps/archive/<año>/` usando una operación de Git explícita.
6. Agregá una sola fila a `roadmaps/archive/README.md`; retiralo del índice abierto mediante `scripts/roadmap.ps1 index`.
7. Ejecutá `pwsh -NoProfile -File scripts/roadmap.ps1 check`, `git diff --check` y los enlaces/comandos de documentación relevantes.

## Verificación

- El roadmap ya no existe bajo `roadmaps/open/`.
- `CLOSEOUT.md` contiene fecha, commit, gates, docs estables y deuda excluida.
- `pwsh -NoProfile -File scripts/roadmap.ps1 check` devuelve 0 y el índice abierto no lo menciona.

## Anti-patrones

- ❌ Archivar para limpiar el tablero sin cumplir la condición de cierre.
- ❌ Dejar documentación futura/prescriptiva en `docs/` como si estuviera implementada.
- ❌ Copiar todo el historial al closeout; Git ya lo conserva.
- ❌ Mantener el roadmap cerrado en el índice activo “por referencia”.
