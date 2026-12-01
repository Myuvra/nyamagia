---
id: TE-DETECT-GAMING
kind: tesela
maturity: seed
version: 0.1.0
---

# Detectar lo que no está vivo

**Concepto.** Detectá el gaming de un sistema de reciprocidad por **señales de grafo y tiempo**:
ciclos cerrados A↔B reiterados, ráfagas en ventanas cortas, baja diversidad de contrapartes,
camarillas que sólo interactúan entre sí —y respondé con una **espera + revisión humana** y
confianza **ponderada por diversidad**, no con conteos crudos ni castigo automático. De la *«luz
sagrada»* anti-abuso de Kuro, entra como observación de su obra.

**Palanca.** Mirá la estructura (ciclos, ráfagas, diversidad), no el volumen; ante la duda, hold y
ojo humano.

**Qué la encarna acá (lente, no código).** Extiende `TE-SHARED-COMMONS` con un método de detección;
«contar no es cubrir» (`TE-VERIFY-WITHOUT-ORACLE`); diversidad de revisores sobre cantidad de
revisores (tres agentes que citan un resumen son uno).

**Límite y falsador.** Lente (interpretación). Si no hay recurso compartido que gamear, las señales
no significan nada. Los detalles cripto de Kuro quedan en su mundo.

**Ejemplo genérico (mazo agnóstico).** Marcar anillos de revisión y auto-aprobaciones en un sistema
de PRs.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md);
`paired_with` `TE-SHARED-COMMONS`. Procedencia: Kuro, `D:\IAS\Kuro`.
