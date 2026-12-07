---
id: TE-VALIDITY-BEFORE-RERUN
kind: tesela
maturity: observed
version: 0.2.0
---

# La validez va antes del reintento

**Concepto y realemas.** Antes de decidir si una investigación se repite, clasificá la corrida con
los criterios congelados antes de observar sus resultados. Una corrida **inválida** no permite
interpretar el resultado porque falló la instrumentación, la partición, la captura o una condición de
validez preregistrada. Un resultado **válido y adverso** sí permite interpretar la evidencia y activa
el falsador o el bloqueo previsto. Sólo la primera clase vuelve epistemológicamente admisible reparar
la causa, volver a congelar el protocolo y usar una cohorte nueva; no autoriza por sí sola otro gasto
ni crea un presupuesto infinito de reintentos. El protocolo y la autoridad vigente deben haber
previsto ese fallback. Repetir la segunda clase buscando una muestra favorable sería elegir evidencia
por resultado. `RE-REVIEWABLE-CHANGE` aporta el límite de decisión: la reclasificación y sus
consecuencias deben poder revisarse, no quedar implícitas en un rerun.

**Implementación y dependencias.** Es una regla de investigación, no código de runtime. `RM-001`
la ejerció en dos corridas A4: la primera quedó inválida por pérdida de procedencia de instancia; el
fallback preregistrado permitió congelar R2 y usar sujetos nuevos. R2 también quedó inválida cuando el
runner de olvido omitió el perfil de la conversación. Agotado el fallback autorizado, esa segunda
invalidez no habilitó una R3: la decisión humana cerró la investigación como fallida sin interpretar
los probes incompletos. La entrada es un protocolo con criterios de validez, falsadores y presupuesto
de fallback congelados; la salida es una clasificación con evidencia y una decisión de cierre o nueva
corrida completa. El verificador aporta la clasificación y una persona conserva la decisión sobre
gasto, teoría, alcance o producto.

**Documentación y reutilización.** Componela con
`roadmaps/workflows/roadmap-research.md`: primero se congelan hipótesis, datos, falsadores y fallbacks;
después esta tesela decide qué clase de salida puede admitir una repetición. Es reutilizable en pilotos
preregistrados, experimentos y spikes donde una medición puede quedar ininterpretable. No reemplaza
la receta de recuperación de trabajos interrumpidos: allí el problema son efectos durables parciales,
no la validez epistémica de una muestra.

**Evidencia y mantenimiento.** La distinción fue observada en una investigación real y gobernó dos
salidas inválidas diferentes en `RM-001`. La evidencia vive en
`roadmaps/archive/2026/RM-001-cognicion/evidence/a4-longitudinal.preflight-failed.json`,
`roadmaps/archive/2026/RM-001-cognicion/evidence/a4-longitudinal-v2-result.md`,
`roadmaps/archive/2026/RM-001-cognicion/tasks/A4-invalid-outcome-decision.md` y
`roadmaps/archive/2026/RM-001-cognicion/CLOSEOUT.md`. Por eso la madurez propuesta es `observed`,
no `reused`: todavía no hay una aplicación independiente en otro dominio o roadmap. Revisarla si
otra investigación demuestra que el presupuesto de fallback necesita una forma más precisa.

**Límite y falsador.** Una falla descubierta después del resultado puede invalidar una corrida sólo si
evidencia concreta demuestra que impide interpretarla bajo el protocolo congelado. Que el resultado
sea incómodo, inesperado o contrario a la hipótesis no es evidencia de invalidez. Una invalidez tampoco
es permiso automático para seguir: si el fallback preregistrado está agotado o la autoridad no cubre
otra corrida, corresponde cerrar o pedir una decisión nueva. Si un dominio no puede distinguir
previamente validez de resultado, esta tesela no autoriza un reintento automático: la clasificación
queda bloqueada para una decisión explícita.

**Relaciones.** `SP-GERMINIA` `proposes` esta revisión;
`TE-VALIDITY-BEFORE-RERUN` `paired_with` `TE-RECOVERABLE-LONG-RUNNING-WORK` porque ambas gobiernan
reintentos pero separan validez de muestra y recuperación de efectos; también `paired_with`
`RE-REVIEWABLE-CHANGE` porque la razón, la autoridad y la consecuencia de cada clasificación deben
ser legibles.
