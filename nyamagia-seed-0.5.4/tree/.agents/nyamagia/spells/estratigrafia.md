---
id: SP-ESTRATIGRAFIA
kind: spell
maturity: observed
version: 0.2.0-an
---

# Estratigrafia — leer las capas antes de proponer significado

**Etimología.** `Estratigrafia` toma el nombre de la voz española
*estratigrafía*: el estudio y la ordenación de estratos. Aquí es una metáfora
operativa para contrastar capas históricas de un repositorio. No se afirma una
genealogía mágica ni que las capas técnicas equivalgan a estratos geológicos.

## Invocación y contexto

Invocar `estratigrafia backfill` cuando un concepto del dominio aparece en la
documentación, en el comportamiento implementado y en la historia del proyecto,
pero todavía no tiene un realema que preserve su significado y sus límites.

Es una especialización local de [Germinia](germinia.md) y
[Vincularia](vincularia.md). No reemplaza ninguna de las dos: Germinia conserva
el origen empírico de la propuesta y Vincularia vuelve visibles realidad,
relaciones y autoridad.

## Capas obligatorias

1. **Documentación estable.** Una fuente vigente bajo `docs/` que declare el
   comportamiento o la distinción del dominio.
2. **Implementación ejecutable.** Al menos una fuente bajo `src/` y una prueba
   bajo `tests/`, con citas textuales que sostengan el concepto y su frontera.
3. **Historia deliberada.** Al menos un roadmap y un commit Git alcanzable que
   expliquen por qué existe la forma actual.

Una ruta sin cita no es evidencia. Una coincidencia de nombres no prueba
equivalencia semántica. Cuando las capas discrepan, conservar la contradicción;
no elegir silenciosamente la versión más cómoda.

## Procedimiento

1. Delimitar una sola distinción del dominio y buscar primero realemas activos o
   pendientes equivalentes.
2. Reunir un ledger de las tres capas. Cada entrada incluye ruta o commit, cita
   exacta y afirmación acotada.
3. Escribir voluntad y autoridad: personas afectadas, quién puede decidir qué y
   cómo se expresa desacuerdo o negativa. Un perfil técnico no se presume dueño.
4. Incluir por lo menos un límite y una contradicción o tensión observada, aun si
   la contradicción consiste en una transición legacy todavía tolerada.
5. Preparar el realema con `status: pending` bajo
   `.agents/nyamagia/drafts/realemas/` y validar el archivo con el script de la
   skill. Copiarlo a evidencia de roadmap cuando haga falta una huella versionada.

## Límites, salida y cierre

Estratigrafia sólo produce candidatos inactivos. No agrega el realema al
`registry.json`, no cambia madurez por sí sola y no convierte una cita en
autorización. Tampoco crea un realema para cada clase: si la documentación
existente ya conserva la distinción sin pérdida, informar que no hay backfill
útil.

La salida incluye el borrador, el ledger validado, diferencias entre capas y la
pregunta de revisión. Una validación verde prueba estructura y procedencia, no
verdad universal ni consenso. La activación posterior sigue
[Evolution](../contracts/evolution.md) y cierra con una Concordia separada.

**Dependencias:** [Germinia](germinia.md), [Vincularia](vincularia.md),
[Concordia](concordia.md), [Archivista](../roles/archivista.md),
[Cartógrafa](../roles/cartografa.md) y [Guardiana](../roles/guardiana.md).

**Origen observado:** RM-006-NYA-01, primer backfill sobre `CharacterInstance` y
portabilidad, 2026-11-27.

