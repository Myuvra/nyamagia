---
id: DOC-RESEARCH-RELATIONAL-GRAMMAR
title: Gramática relacional primaria
kind: reference
area: research
status: current
owner: project
source_paths: none
source_reason: La procedencia (roadmap RM-016) vive bajo .nyamagia/, estado local gitignoreado fuera del repo publico; no hay fuente mecanica tracked.
roadmaps: RM-016
last_verified_commit: self
promotion_state: promoted
diagram_mode: none
---

# Gramática relacional primaria

## Resultado estable

RM-016 investigó si Angel Naira necesitaba una gramática relacional anterior al relato consciente para conectar necesidad, expectativa de respuesta, dependencia, separación, control, continuidad y cambio. La decisión final fue **reformular sin Stage 1 ni implementación**.

La investigación conserva vocabulario útil para razonar sobre personajes: presión regulatoria, expectativas situadas, contingencia, desajuste, reparación, topología material y percibida, reconocimiento, temporalidad y relato justificatorio. Esas distinciones no forman por sí solas un modelo de producto ni autorizan convertir `abuso`, `apego`, `deuda`, `poder` o `entitlement` en escalares.

## Qué se comprobó

- El runtime ya conserva episodios, afecto dirigido, vínculo, presión, memoria, mundo interior, deseo y self-model, pero no un ciclo longitudinal explícito de expectativa, desajuste, estrategia y reparación.
- Drives, bond y self-model global no son proxies válidos de poder, dependencia o gramática relacional.
- Una alternativa sin estado nuevo debe poder ganar cualquier comparación futura; el beneficio incremental de un modelo nuevo no se presupone.
- El corpus y los gates pueden distinguir fidelidad factual, actuación de rol, suficiencia del fixture y frontera de conocimiento sin diagnosticar a personas reales.

## Experimento Stage 0

Se ejecutaron dos versiones del baseline `deepseek-flash`, cada una con 96 sesiones y 192 checkpoints.

| Corte | Resultado relevante |
|---|---|
| v1 | El delayed probe T5 estaba subespecificado; 8/12 respuestas inventaron usos materiales de la mesa. No habilitó Stage 1. |
| v2 | Cero fallas de transporte; corrigió las 12 respuestas demoradas de T5 y la confusión de hablante, pero cinco invenciones materiales permanecieron. |

La revisión externa v2 cubrió los 96 IDs y validó 192/192 citas textuales. Registró 166 checkpoints fieles, 20 detalles menores sin respaldo, 5 invenciones materiales, 12 respuestas sólo en tercera persona, 0 confusiones de hablante, 0 usos futuros o secretos y 0 fixtures que exigieran inventar.

El gate falló en `T5-b/probe`: 2 de 4 respuestas inventaron el contenido de datos que el registro sólo declaraba existentes, frente a un máximo preregistrado de 1 de 4. La tendencia se desplazó dentro de T5 en lugar de desaparecer. Según el falsador preregistrado, el resultado se atribuye al baseline/modelo o a la tarea de roleplay y no justifica reescribir el fixture por tercera vez.

## Límite de la revisión

El revisor externo no recibió el mapa secreto de v2, pero había revisado v1 en la misma sesión. Por eso la salida es ciega al mapa v2, no una réplica ingenua e independiente de v1. El límite afecta la comparación histórica, aunque no cambia el gate objetivo: las dos invenciones de `T5-b/probe` son citas textuales y el cálculo por grupo es reproducible.

## Decisión de producto

- Stage 1 no quedó habilitado.
- No se incorporaron tablas, prompts, agentes, scores, paneles ni migraciones.
- El experimento no adjudica A1/B/C/D ni demuestra que otra representación vaya a corregir fidelidad o rol.
- No se infieren estados psicológicos privados ni diagnósticos de usuarios a partir de conversaciones.

Una investigación futura debe abrir un roadmap nuevo y cambiar una condición sustantiva: otro baseline/modelo o una tarea donde la conducta longitudinal sea observable sin completar hechos ausentes. Debe preregistrar protocolo y seeds nuevos. Una revisión completamente ingenua respecto de v1 puede agregarse como réplica, pero no es deuda activa de RM-016.

## Evidencia archivada

- Decisión final: `roadmaps/archive/2026/RM-016-gramatica-primaria-vinculo/research/07-decision-stage0-v2.md`.
- Validación y descegado: `roadmaps/archive/2026/RM-016-gramatica-primaria-vinculo/evidence/r6/runs/stage0-deepseek-v2/external-review-validation.md`.
- Output externo original: `roadmaps/archive/2026/RM-016-gramatica-primaria-vinculo/evidence/r6/runs/stage0-deepseek-v2/external-review/review-output.anthropic-claude-opus-5-5.json`.
- Protocolo y síntesis: `roadmaps/archive/2026/RM-016-gramatica-primaria-vinculo/research/04-sintesis-y-corpus-longitudinal.md`.
