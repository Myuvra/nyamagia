---
id: TE-STATUS-BEFORE-VALUES
kind: tesela
maturity: seed
version: 0.1.0
---

# El estado precede a los valores

**Concepto.** En un resultado tipado, clasificá primero el estado y recién después interpretá
los campos que ese estado vuelve significativos. Que haya números, un payload o un plan no los
convierte por sí solo en una solución, un éxito o una acción ejecutable. Los datos que un estado
no habilita pueden conservarse como diagnóstico; no deben narrarse como resultado válido ni
rellenarse con valores neutros que oculten su ausencia.

**Palanca.** Hacé explícito el mapa `estado -> campos interpretables -> acciones permitidas`.
La presencia estructural de un campo y su significado operativo son contratos distintos.

**Qué la encarna acá (lente, no código).** `CharacterCartridgeImportPlanResult` puede conservar
un plan inspeccionable bajo `Ready`, `Incomplete` o `Rejected`, pero sólo `Ready` habilita tratarlo
como plan aplicable. `CodeRunManager` puede conservar `ResultJson` en una corrida `Failed`: allí es
evidencia diagnóstica, no una ejecución completada. La clasificación gobierna la lectura sin borrar
la evidencia parcial.

**Nota de transferencia.** En la fuente, el estado normalizado de un solver gobierna si punto,
objetivo, gap, duales o slacks tienen significado; el schema exige `solution: null` para varios
estados sin solución. La relación que viaja es más general: un discriminante de estado selecciona
la semántica legal del resto del resultado. Supone estados definidos, observables y suficientemente
estables; no transfiere los estados de optimización, certificados, tolerancias ni diagnósticos del
solver. La consecuencia observable es que consumidores y renderers ramifican por estado antes de
leer o presentar los campos condicionados.

**Límite y falsador.** Un estado exitoso no prueba que el modelo, los datos o la decisión sean
correctos. Si el estado se calcula justamente inspeccionando los valores, puede hacer falta una
validación en dos fases en vez de un gate previo. Si dos estados permiten exactamente las mismas
lecturas y acciones, la distinción no aporta. La tesela queda refutada en un dominio donde los
campos tienen significado independiente y estable para todos los estados, o donde seguir el estado
oculta sistemáticamente evidencia más confiable que la propia etiqueta.

**Ejemplo local (mazo de instancia).** Un cartucho `Incomplete` puede mostrar actores sin binding
para que la persona los resuelva, pero no se presenta como un import listo ni se aplica.

**Ejemplo genérico (mazo agnóstico).** Una tarea asíncrona `failed` puede devolver logs y progreso
parcial; esos campos explican la falla, pero no son el producto de una tarea `completed`.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md);
`paired_with` `TE-VALIDITY-BEFORE-RERUN` porque ambas separan clasificación e interpretación, y
`paired_with` `TE-ALWAYS-AN-ANSWER` porque una respuesta parcial diagnosticada no debe fingir éxito.
Procedencia: `nyamagia-extended-seed-0.1.0`,
`tree/.agents/nyamagia/realemas/status-before-values.md` y
`tree/.agents/nyamagia/packs/optimization-lab/contracts/optimization-result-v1.schema.json`,
parafraseados y triangulados el 2026-12-04.
