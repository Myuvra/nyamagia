---
id: TE-RECURRING-PATCH
kind: tesela
maturity: seed
version: 0.1.0
---

# El parche que vuelve

**Concepto.** Un arreglo funciona a corto plazo pero tiene consecuencias demoradas e
imprevistas que exigen más del mismo arreglo. Arquetipo *soluciones rápidas que fallan* de
Senge, parafraseado; entra como observación de su obra.

**Palanca.** No descuides el largo plazo; preferí un remedio duradero, o usá el parche
sólo para ganar tiempo mientras trabajás en el remedio.

**Qué la encarna acá (lente, no código).** Un workaround rápido que genera roturas
recurrentes. La contramedida vivida en este repo: un sanitizador que normaliza la entrada
en el chokepoint (duradero) en vez de hacks por llamada; el incidente del borrado en
pánico dejó la regla de ir a la causa raíz.

**Límite y falsador.** Lente (interpretación). Si el arreglo no tiene contragolpe demorado,
es simplemente un arreglo. Los ejemplos de financiación/mantenimiento de Senge quedan en
su dominio.

**Ejemplo genérico (mazo agnóstico).** Silenciar un test intermitente en vez de arreglar
la condición de carrera.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md).
Procedencia: Senge, *La quinta disciplina*, Apéndice 2.
