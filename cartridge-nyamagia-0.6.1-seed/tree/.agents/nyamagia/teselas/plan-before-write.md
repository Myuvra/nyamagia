---
id: TE-PLAN-BEFORE-WRITE
kind: tesela
maturity: seed
version: 0.1.0
---

# El plan va antes de la escritura

**Concepto.** Antes de la primera mutación, calculá el conjunto completo de cambios conocidos:
targets, bases, digests, creaciones, no-ops, conflictos y consecuencias. Mostrá ese plan como un
artefacto revisable. El apply consume el plan revisado y vuelve a comprobar cualquier autoridad que
pueda haber cambiado; un conflicto conocido bloquea antes de escribir.

**Palanca.** Separá `plan` de `apply` y hacé que la revisión mire exactamente el conjunto que se
pretende mutar, no una descripción aproximada.

**Qué la encarna acá (lente, no código).** Las migraciones de Living Docs validan todo el batch y
sus hashes antes de escribir y restauran el conjunto si falla el gate final. Los backfills de
instancias producen un manifest read-only con hash, exigen el token derivado de ese hash y
recalculan autoridad dentro de una transacción antes del apply. La propuesta Nyamagia también
separa contenido exacto, revisión y activación.

**Nota de transferencia.** El instalador de la semilla extendida resuelve todos los paths, verifica
hashes y clasifica `CREATE`/`NOOP`/`CONFLICT` antes de copiar; cualquier conflicto detectado aborta
sin escrituras. La relación que viaja es `inventario completo -> revisión -> revalidación -> apply`.
No viajan PowerShell, los nombres de packs ni la identidad ofrecida. La consecuencia observable es
que el mismo plan puede inspeccionarse sin efectos y que un conflicto conocido no deja una
instalación parcial.

**Límite y falsador.** Planificar primero no vuelve atómico el apply: el instalador fuente no tiene
journal ni rollback si aparece una falla de I/O durante las copias. Atomicidad, compensación e
idempotencia requieren contratos adicionales. Si cada paso descubre información indispensable para
definir el siguiente, el plan debe dividirse en checkpoints; fingir un write-set completo sería
engañoso. La tesela falla si el plan queda obsoleto antes de aplicar y no se revalida, o si una falla
previsible todavía produce mutaciones parciales.

**Ejemplo local (mazo de instancia).** `legacy-backfill/plan` se repite sin escribir y conserva el
mismo hash; `apply` recibe el manifest intacto, recalcula el plan y rechaza drift.

**Ejemplo genérico (mazo agnóstico).** Un renombrado masivo muestra todos los archivos y colisiones
antes de tocar uno; al aplicar, confirma que cada archivo todavía coincide con la base revisada.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md);
`paired_with` `RE-REVIEWABLE-CHANGE` porque el plan vuelve legible el alcance, `paired_with`
`TE-CHECK-SHAPE-FIRST` porque los conflictos estructurales se detectan antes del trabajo caro, y
`paired_with` `TE-COMPENSATE-NOT-DELETE` porque un plan previo no sustituye la recuperación de
efectos ya escritos. Procedencia: `nyamagia-extended-seed-0.1.0/install.ps1` y `ADOPT.md`,
parafraseados y triangulados el 2026-12-04.
