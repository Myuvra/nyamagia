# Germinia prospección

Invocá `germinia prospección — <área o pregunta>` (también `germinia prospeccion`) para buscar prácticas que convenga conservar en el repositorio vivo. La raíz de [Germinia](../spells/germinia.md) es el latín *germen*, brote. *Prospección* nombra la exploración que puede encontrar algo aprovechable. El resultado puede ser una referencia existente, una corrección, un candidato o una búsqueda cerrada sin novedades.

## Por dónde empezar

Delimitá la revisión por módulos, rutas o comportamientos. Si el pedido abarca todo el repositorio, armá un mapa de áreas a partir de sus índices de código y documentación y dividilo en lotes reanudables. Registrá revisión de Git, áreas incluidas y un presupuesto finito antes de leer en profundidad. Como punto de partida, un área, hasta tres rondas y hasta doce fuentes distintas de evidencia por ejecución. Estos topes se pueden ajustar al pedido antes de empezar. Contá cada ruta o commit usado para sostener una conclusión una sola vez, aunque lo lean dos agentes. Consultar un índice para localizar una ruta es navegación. Abrir una ficha para afirmar que ya cubre el caso consume una fuente. Cuando el presupuesto termina en el índice, la posible equivalencia queda como pista. Repartí las fuentes restantes al delegar para que todos compartan el mismo presupuesto. Al retomarlo, empezá por el siguiente lote o la pista pendiente y revalidá las fuentes que cambiaron.

## Una ronda

1. Partí de un comportamiento concreto y su guía. Contrastá documentación estable, código y pruebas con el catálogo, sus alias y los borradores pertinentes. Seguí historia o un consumidor cuando permitan decidir algo concreto. La tríada de seguimiento es **pregunta, fuente y decisión que podría cambiar**.
2. La orquestadora distribuye preguntas independientes entre agentes reales según los roles que hagan falta y la capacidad del entorno. Cartógrafa delimita significados y usos, Artífice rastrea símbolos/pruebas, Archivista comprueba procedencia, Arquitecta contrasta composición y reutilización, Revisora busca contraejemplos y Guardiana examina límites de autoridad. Convocá sólo a quienes tengan una pregunta pendiente. Dales rutas acotadas, trabajo de lectura y una devolución de evidencia y límites. La orquestadora reúne los resultados, deduplica pistas, administra el presupuesto y prepara las propuestas que correspondan. Si el entorno sólo permite pasadas secuenciales, declaralo; una revisión que exige independencia queda pendiente hasta disponer de ella.
3. Por cada hallazgo, anotá fuente y símbolo o pasaje, el equivalente activo o pendiente más cercano, un caso de uso y qué se perdería si sólo enlazáramos lo existente. Si alcanza con un enlace o con corregir una ficha, elegí esa salida. Una coincidencia textual o la cantidad de archivos visitados por sí solas no demuestran reutilización.
4. Para abrir otra ronda, señalá una fuente nueva y qué conclusión podría cambiar. Deduplicá por pregunta y fuente entre agentes y rondas. Descartá vueltas que vuelvan a leer la misma evidencia sin una diferencia concreta.

## Qué merece una propuesta

| Candidato | Evidencia que permite discutirlo |
| --- | --- |
| Tesela | Concepto definido con realemas, referencias a snippets y documentación del comportamiento, un uso y un límite según la [plantilla](../templates/tesela.md). Cuando falte un vínculo, registrá qué fuente permitiría comprobarlo. Una oportunidad detectada se puede conservar aparte con su evidencia. |
| Realema | Distinción relevante para alguien, efecto observable, quién decide y qué tensión queda. Para backfill, [Estratigrafia](../spells/estratigrafia.md) exige guía estable, fuente y prueba, roadmap y commit, con citas y validación. |
| Conjuro | Transformación útil ya practicada, entrada, salida, autoridad y cierre. Comprobá primero si basta un conjuro vigente, una fórmula o un ajuste. Conservá la etimología en el [contrato](../templates/contract.md). |

Si falta evidencia, guardá la pregunta y la fuente que podría resolverla. Un candidato apto puede pasar a una propuesta inactiva mediante [Evolución](../contracts/evolution.md). Una propuesta generada durante esta búsqueda no sirve de evidencia para otra vuelta.

## Cuándo terminar

- **Alcance cubierto.** Se revisaron los lotes previstos y ya no hay pistas nuevas que pudieran cambiar una decisión. Cero candidatos es un resultado completo.
- **Corte parcial.** Se llegó al presupuesto o falta una fuente, capacidad o área por revisar. Entregá lo cubierto, lo que falta y una pista o lote preciso para retomar. La orquestadora puede cerrar antes cuando todas las pistas convergen en algo ya documentado y el alcance acordado quedó cubierto.
- Al cerrar, informá fuentes y áreas examinadas, equivalencias y descartes con motivo, candidatos si los hay, agentes que efectivamente participaron y motivo de cierre. Sólo se vuelve a abrir con otra fuente que pueda cambiar una conclusión, un cambio relevante en el repo o una ampliación explícita del alcance.
