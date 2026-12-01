---
id: TE-COMPENSATE-NOT-DELETE
kind: tesela
maturity: seed
version: 0.1.0
---

# Compensá, no borres

**Concepto.** Reversibilidad por **acciones compensadoras** sobre un registro **append-only**,
invocadas sólo desde el orquestador, con una **ventana de espera** antes de un commit riesgoso —no
un undo destructivo. De la *saga de retorno* de la cripto de favorcitos de Kuro, entra como
observación de su obra.

**Palanca.** Revertí compensando, no borrando; conservá la historia y agregá la corrección.

**Qué la encarna acá (lente, no código).** Nuestro reviewable-change + las transacciones y `recover`
del runtime; el reconcile-luego-apply de Healer; «retirar sólo con un paso reversible». El `apply`
escribe un recibo y un journal; nada se borra en duro.

**Límite y falsador.** Lente (interpretación). Si una acción no tiene efecto externo, un undo simple
alcanza. La tokenomics FAV/THANK de Kuro queda en su mundo.

**Ejemplo genérico (mazo agnóstico).** Una saga que emite un reembolso en vez de borrar la fila del
pedido.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md);
`paired_with` `RE-REVIEWABLE-CHANGE`. Procedencia: Kuro, `D:\IAS\Kuro`.
