---
id: TE-EXPORT-DOUBLE-READ
kind: tesela
maturity: reused
version: 0.1.0
---

# Doble lectura al exportar

Usá esta receta cuando un ZIP combina datos que pueden cambiar mientras los estás leyendo. En Angel Naira, quien solicita la exportación en la superficie administrativa elige una instancia de un mundo o una lista de archivos de Knowledge. «Doble lectura» nombra el gesto de volver a consultar esa selección antes de entregar el archivo.

1. Definí qué datos identifican la versión que vas a exportar. Leelos para la selección pedida y conservá los valores o una huella reproducible.
2. Capturá los datos relacionados. Volvé a leer con la misma selección y el mismo orden. Si cambió un valor comparado, descartá la captura. Un nuevo intento empieza desde la primera lectura.
3. Cuando las lecturas coincidan, armá el ZIP con los datos de la captura y pasalo por su inspector antes de entregarlo. Esa última prueba comprueba el archivo que va a recibir la persona.

| Uso comprobado | Qué se vuelve a leer | Prueba que distingue un intento válido de uno mezclado |
|---|---|---|
| Cartucho de personaje | `CharacterCartridgeExportService.ExportAsync` compara dos huellas del estado del mundo, instancia, plantilla, asignaciones y conversaciones. También compara dos capturas de los eventos de las conversaciones seleccionadas. | Al agregar un evento durante la exportación, el primer intento aborta. El siguiente, con la fuente estable, incluye el evento. |
| Bundle de Knowledge | `KnowledgeBundleExportService.ExportAsync` lee las filas de Postgres antes y después de obtener los chunks de Qdrant. Compara las filas seleccionadas. Los vectores se obtienen una sola vez. | Cambiar el nombre de un archivo en Postgres mientras se obtienen sus vectores hace abortar la exportación. El test usa Postgres real y una fuente de vectores simulada. |

**Hasta dónde alcanza.** Dos lecturas pueden coincidir aunque un valor haya cambiado y vuelto al original entre ambas. En Knowledge, dos juegos de vectores distintos con la misma forma y con filas de Postgres idénticas pueden pasar la comparación. Si el consumidor necesita una instantánea común de todos los almacenes, hace falta otra garantía. Revisá esta ficha si cambia la selección, la huella o el número de lecturas.

**Fuentes mantenidas** (rutas desde la raíz del repositorio)

- Personaje · `docs/operaciones/cartuchos-personaje.md`, `src/AngelNaira.Infrastructure/Portability/CharacterCartridgeExportService.cs` y `tests/AngelNaira.IntegrationTests/CharacterInstances/CharacterCartridgeExportServiceTests.cs` (`Export_aborts_on_concurrent_event_append_and_a_stable_retry_succeeds`).
- Knowledge · `docs/operaciones/knowledge-base.md`, `src/AngelNaira.Infrastructure/Portability/KnowledgeBundleExportService.cs` y `tests/AngelNaira.IntegrationTests/KnowledgeBundleExportServiceTests.cs` (`KnowledgeBundle_export_rejects_source_mutated_during_capture`).
