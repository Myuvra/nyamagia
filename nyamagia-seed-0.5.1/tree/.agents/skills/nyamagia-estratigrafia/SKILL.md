---
name: nyamagia-estratigrafia
description: "Triangula documentación estable, código/tests e historia roadmap/Git para proponer —sin activar— realemas faltantes con autoridad, límites y contradicciones trazables."
triggers: [estratigrafia, backfill, realema, documentacion, codigo, historia, concepto]
---

# Estratigrafia

Cuando esas fuentes no estén ya presentes y vigentes en el contexto, leer
[el índice](../../nyamagia/INDEX.md), [el bridge](../../nyamagia/contracts/bridge.md),
[Germinia](../../nyamagia/spells/germinia.md),
[Vincularia](../../nyamagia/spells/vincularia.md) y
[el contrato canónico](../../nyamagia/spells/estratigrafia.md). Reutilizar el
contexto actual y cargar sólo las fuentes que afecten el concepto elegido.

## Backfill

1. Delimitar una única distinción del dominio y buscar realemas activos o
   borradores equivalentes antes de crear otro.
2. Triangular tres capas obligatorias:
   - documentación estable bajo `docs/`;
   - implementación actual con al menos una fuente bajo `src/` y una prueba bajo
     `tests/`;
   - historia con al menos un roadmap y un commit Git alcanzable.
3. Citar texto exacto de cada archivo o mensaje del commit. Explicar qué sostiene
   cada cita y conservar las discrepancias entre capas.
4. Especificar voluntad, autoridad y formas de negativa; incluir al menos un
   límite y una contradicción o tensión.
5. Escribir el candidato con `status: pending` en
   `.agents/nyamagia/drafts/realemas/`. Nunca añadirlo al registro ni presentarlo
   como contrato activo en esta ejecución.
6. Validarlo de forma reproducible:

```powershell
python .agents/skills/nyamagia-estratigrafia/scripts/validate_realema.py `
  --repo . `
  --input .agents/nyamagia/drafts/realemas/RE-EXAMPLE.md
```

El ledger se incluye bajo `## Evidence ledger` como un bloque JSON con schema
`angelnaira.realema-evidence/v1`. Sus capas se llaman `stable_docs`,
`implementation` e `history`. Las entradas de archivos llevan `path`, `quote` y
`claim`; las de Git llevan `commit`, `quote` y `claim`. `contradictions` y
`limits` son listas no vacías.

## Cierre

Informar la ruta del candidato, su hash, las capas utilizadas, contradicciones y
límites. Una validación verde comprueba procedencia y forma, no consenso. Si una
capa falta o la evidencia no puede verificarse, no rellenarla por intuición:
dejar el backfill bloqueado o concluir que todavía no hay base para el realema.

