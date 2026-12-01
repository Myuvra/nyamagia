---
id: TE-RECOVERABLE-LONG-RUNNING-WORK
kind: tesela
maturity: reused
version: 0.1.0
---

# Receta para retomar trabajo interrumpido

Usala al diseñar o revisar un trabajo que puede quedar a medias con efectos persistidos. Antes de elegir un reintento, contestá tres preguntas con evidencia del subsistema.

1. **¿Qué sobrevivió?** Identificá la unidad de trabajo, el estado durable, la entrada que permitiría repetirla y los efectos que pudieron quedar escritos. Una entrada en el log por sí sola no demuestra que el resultado esté completo.
2. **¿Quién decide retomar?** Identificá el estado que admite recuperación automática, el que requiere una acción humana y el que invalida una reanudación vieja. Dejá visible si se reutiliza la unidad original o se crea otro intento.
3. **¿Qué evita repetir efectos?** Especificá qué se limpia, reconcilia o conserva antes de volver a escribir y cómo se verifica el resultado. Si un efecto previo quedó indeterminado, verificá su destino antes de repetir la operación.

| Caso | Qué queda y quién decide | Cómo comprobar el resultado |
| --- | --- | --- |
| Documento de Knowledge | Si el host cae en `Processing`, el servicio recupera el documento que conserva `ContentText`, limpia los puntos previos de ese archivo y reindexa desde el original. Un `Error` terminal requiere intervención administrativa. | Tras interrumpir y reiniciar, comprobar `Active` y comparar `ChunkCount` con los puntos de su `file_id` en Qdrant. Mientras figura `Processing` puede haber puntos parciales. |
| Modo Roadmap del taller | Al arrancar, la corrida huérfana queda interrumpida. La persona elige **Retomar** para la misma tarea vigente. Se prepara una corrida nueva y se conserva la transcripción anterior. | Repetir la detección del huérfano y comprobar que es idempotente. Verificar identidad nueva, historial anterior intacto y rechazo de una reanudación desplazada por una sesión posterior. Revisar los efectos ya escritos en el workspace antes de volver a ejecutar un paso. |

**Fuentes mantenidas.**

- Knowledge · `docs/operaciones/knowledge-base.md`, `src/AngelNaira.Api/Services/PersonalityKnowledgeRecoveryHostedService.cs` y `tests/AngelNaira.Infrastructure.Tests/Memory/PersonalityKnowledgeRecoveryTests.cs`.
- Taller · `tests/AngelNaira.Pipeline.Tests/RoadmapRecoveryTests.cs` y `roadmaps/archive/2026/RM-015-taller-modos-roadmap/evidence/manual-smoke.md`.

**Límite.** Un rollback que restaura archivos al estado anterior resuelve otro problema. Para trabajos breves sin efectos durables alcanza con verificar el resultado ordinario. Revisar los ejemplos si cambia el dueño del reintento o la forma de comprobar sus efectos.
