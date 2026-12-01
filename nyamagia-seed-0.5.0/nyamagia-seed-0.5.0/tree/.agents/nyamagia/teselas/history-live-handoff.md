---
id: TE-HISTORY-LIVE-HANDOFF
kind: tesela
maturity: observed
version: 0.1.0
---

# Unir el historial con los mensajes en vivo

**Cuándo sirve.** Un proceso ya está produciendo mensajes mientras el cliente abre su vista. Durante la suscripción puede llegar un turno que también aparezca en el historial. La receta necesita un historial consultable para la misma conversación y un ID estable por mensaje en ambas vías. El caso observado es la apertura de un sueño de Angel Naira.

1. Esperá a conocer el perfil y la conversación. Antes del primer `await`, decidí si corresponde recuperar el historial. En sueños esa decisión sobrevive a la desaparición temporal del resumen de la lista. El cliente reconoce `dreamNormal`, `dreamWet` o el prefijo durable `dream-`.
2. Unite con el par conversación–perfil. Cuando el join termina con éxito, pedí el historial de esa conversación. Mientras tanto pueden seguir entrando mensajes. En el adaptador, el error de conversación todavía ausente admite esperas acotadas. El rechazo de perfil se propaga desde el helper en el primer intento.
3. Al recibir el historial, mezclalo con los mensajes que el cliente tiene **en ese momento**. Conservá el orden del historial. Para un ID presente en ambas vías, este cliente da prioridad a los campos de la copia recibida en vivo. Agregá al final los IDs que llegaron sólo en vivo. Actualizá la caché de la conversación de origen y mostrá el resultado si esa conversación sigue abierta.

**Un límite del adaptador actual.** Durante una reconexión, `ensureConnected` espera hasta un plazo de ocho segundos. Si devuelve una conexión que sigue fuera de `Connected`, `connect` avisa `onConnectionChange(false)` y resuelve sin invocar `JoinConversation`. La vista puede entonces pedir el historial. Un GET exitoso acredita esa lectura; para afirmar cobertura en vivo hace falta comprobar por separado la unión al grupo.

**Cómo comprobarlo.** Un turno anterior a la suscripción debe aparecer al leer el historial. Un turno que aparece en ambas vías debe mostrarse una sola vez, con los campos recibidos en vivo. Un turno recibido mientras el historial está en vuelo debe seguir ahí después de mezclar. Un perfil rechazado debe dejar de intentar la suscripción. Ver la tarjeta final después de F5, por sí solo, sólo demuestra que el resultado estaba disponible al recargar.

**Fuentes mantenidas.** `frontSrc/src/redesign/App.tsx` (`connectRealtimeScope`) ordena las operaciones. `frontSrc/src/redesign/application/realtimeScope.ts` contiene `shouldConnectRealtimeScope`, `shouldReconcileDreamAfterJoin`, `joinConversationWithRetry` y `mergeConversationMessages`. `frontSrc/src/redesign/adapters/frontSrc/realtimeChat.ts` conecta el reintento al hub. `frontSrc/src/redesign/application/realtimeScope.test.mjs` prueba los helpers y `frontSrc/src/redesign/adapters/frontSrc/realtimeParity.test.mjs` comprueba el cableado sobre el texto fuente.

**Procedencia y límite.** La guía `docs/architecture/character-instances.md` documenta la suscripción. El commit `3c3fc43` y el smoke `roadmaps/archive/2026/RM-017-instancias-personaje-conversaciones/evidence/signalr-suenos-perfil-2026-11-24.md` registran la corrección y una apertura exitosa en Edge. Se verificó un consumidor de la receta completa. Para reutilizarla en otra vista hay que comprobar el alcance del historial, la identidad de los mensajes y qué versión prevalece. La recuperación de mensajes al abrir una vista y la reanudación de un trabajo interrumpido tienen efectos distintos.
