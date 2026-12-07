---
id: RE-OBSERVATION-NOT-INCORPORATION
kind: realema
maturity: seed
version: 0.1.0
---

# Parecencia — Qué pasa del contexto a la memoria

**Nombre y etimología.** Juntamos *parec-* de *parecer* con *-encia* de *creencia*. La mezcla es nuestra. La pista para reconocerla está en «me pareció». Ese *me* conserva a Torbellino como autora de la impresión, incluso el día que recuerda que se equivocó.

Que algo llegue al contexto de un turno permite que la personaja lo tenga en cuenta. Para recuperarlo como recuerdo hace falta saber por qué vía se incorpora, a quién pertenece y de dónde viene. Una impresión propia, incluso equivocada, puede formar parte de la historia de quien la tuvo. Al recuperarla tiene que seguir siendo reconocible como su lectura de aquel momento.

**El caso de Torbellino.** the human dijo «Después hablamos». Torbellino puede recordar «En ese momento me pareció que the human estaba enojada». La frase tiene por autora a the human. La impresión pertenece a esa instancia de Torbellino. Dar por comprobado «the human estaba enojada» cambiaría el sentido del recuerdo. Si más tarde the human dice «Estaba apurada», se puede conservar su aclaración junto con la impresión anterior. Así Torbellino puede recordar tanto lo que creyó como el momento en que reconsideró su lectura.

**Criterio de diseño.** Al recuperar el material, debería poder distinguirse qué ocurrió o se dijo, quién lo interpretó y en qué episodio. La persona puede dar su versión de lo que sentía y la personaja puede revisar lo que entendió. El concepto deja sitio para versiones distintas. No exige un esquema de almacenamiento concreto.

**Borde ya comprobable.** Un mensaje ambiental de Discord puede entrar al contexto con su autor. La ruta ambiental por sí sola no crea facts, episodios ni premisas. Guardar el mensaje para el turno y atribuir una impresión durable son decisiones distintas.

- `docs/discord/guia-discord.md` y `src/AngelNaira.Api/Controllers/DiscordController.cs` · ruta `RecordAmbient`.
- `epica-cognicion/teoria/memoria-de-entidades(1).md` · antecedente de diseño para la evidencia y los huecos de información.
- `roadmaps/archive/2026/HARVEST-2026-11-28.md` · candidato B. El ejemplo y el criterio sobre el recuerdo falible provienen de la revisión con the human. Queda por demostrar su conservación de punta a punta en el producto.

**Cuándo revisarlo.** Si una recuperación pierde el «me pareció», borra la creencia original ante una corrección o atribuye la impresión a otra instancia, comparar el registro de origen con el recuerdo recuperado.
