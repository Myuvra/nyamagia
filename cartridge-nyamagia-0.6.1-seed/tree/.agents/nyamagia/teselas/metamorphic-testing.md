---
id: TE-METAMORPHIC-TESTING
kind: tesela
maturity: observed
version: 0.2.0
---

# Probar por relaciones

**Concepto.** Cuando no podés verificar una salida absoluta, verificá una **relación** entre una
entrada y otra transformada: relajar el presupuesto → el objetivo no decrece; escalar el objetivo
×3 → valor ×3 con el mismo argóptimo; permutar variables → punto mapeado, valor invariante.
Agregá un **control negativo** (un cambio que *debería* romper la relación) para probar que el
chequeo mira lo correcto. Son condiciones *necesarias*, no pruebas completas. De las *pruebas
metamórficas*, cap. 18.3 del libro.

**Palanca.** Sin oráculo, afirmá invariantes y relaciones de transformación; validá el oráculo con
un control negativo.

**Qué la encarna acá (uso observado).** En el cierre de RM-026 se probó la relación «un cartucho
del propio repo produce cero candidatos en Osmosia». El perfil `agnostic` produjo 36 y `seed` 48:
ambos generalizan o sustituyen bytes antes de viajar. La observación mostró que faltaba una
precondición. La relación válida es: **si los bytes empaquetados de cada nodo son iguales a la
fuente actual, el self-diff produce cero candidatos**; si el perfil aplica transformaciones,
las diferencias deben quedar explicadas por esas transformaciones y sus ledgers.

**Límite y falsador.** Si un defecto es común a la fuente y a la transformada, la relación puede
pasar y ocultarlo. Si una relación falla porque omitió una precondición material, primero se corrige
la especificación: el fallo no demuestra por sí solo un defecto de implementación. Un control
negativo sigue siendo necesario para probar que el chequeo detecta una diferencia no permitida.

**Ejemplo genérico (mazo agnóstico).** Ordenar dos veces una lista ya ordenada no la cambia; si el
segundo paso también normaliza mayúsculas, esa transformación debe formar parte de la relación.

**Relaciones.** Propuesta originalmente por
[Harvest Carnival](../workflows/harvest-carnival.md). El uso observado se conserva en el
[cierre de RM-026](../../../roadmaps/archive/2026/RM-026-nyamagia-portable/CLOSEOUT.md).
Procedencia conceptual: *Modelar para decidir*, cap. 18.3.
