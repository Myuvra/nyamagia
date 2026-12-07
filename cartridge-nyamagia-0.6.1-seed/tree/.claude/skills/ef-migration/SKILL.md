---
name: ef-migration
description: "(alias) ahora es el conjuro Metabolia — cambiar el esquema y generar la migración EF Core con el patrón multi-contexto de este repo"
triggers: [migration, ef core, schema, dbcontext, database, column, table]
---

# ef-migration → Metabolia

Esta capacidad ahora es el conjuro **Metabolia**. Invocala por ese nombre; este archivo
se conserva sólo para que el nombre y los disparadores viejos la sigan descubriendo.

- Definición canónica (método, etimología, anti-patrones): `.agents/nyamagia/spells/metabolia.md`.
- Adapter del conjuro: `.agents/skills/nyamagia-metabolia/SKILL.md`.

**Qué hace.** Cambia el esquema y genera la migración EF Core con el patrón exacto de
este repo (varios DbContext, cada uno con su cadena de migraciones). El procedimiento
completo, el contexto y los anti-patrones viven en el hechizo.
