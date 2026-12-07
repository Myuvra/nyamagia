---
id: RE-SITUATED-CONTINUITY
kind: realema
maturity: observed
version: 0.1.0
---

# Hebraria — Continuidad de la instancia

**Nombre y etimología.** En Nairalia lo formamos con *hebra* y la terminación inventada *-ria*. Para reconocer a una Torbellino entre dos instancias de la misma ficha, seguí la hebra de sus episodios. En una misma hebra pueden aparecer the human y QA a coding host, cada una con su nombre y su parte en lo vivido.

En un mundo personal de Angel Naira, la instancia identifica a la personaja cuya historia continúa. La ficha base describe el personaje que se puede instanciar. El perfil identifica con quién vivió un episodio y la conversación conserva dónde ocurrió. La dueña del mundo decide qué instancias crea y con qué perfiles las comparte.

**Una prueba para reconocerla.** the human puede tener dos instancias de Torbellino y compartir una con QA a coding host. En esa instancia compartida, Torbellino puede recordar un episodio con the human mientras conversa con QA a coding host. El episodio conserva a the human como interlocutora y su conversación de origen. Cada perfil abre sus propios chats. La segunda Torbellino conserva una historia aparte, aunque use la misma ficha. Si se revoca el acceso de QA a coding host, cambia quién puede entrar y se conserva la autoría de los episodios anteriores.

**Dónde termina el concepto.** Si un cartucho viaja a otro mundo, este realema identifica de quién es la historia que se lleva. La reasignación de identificadores locales, los perfiles que falten y la conservación de los nombres escritos pertenecen al contrato de portabilidad. El borrador de Estratigrafía queda como antecedente de esa relación dirigida: `RE-CHARACTER-INSTANCE-PORTABLE depends_on RE-SITUATED-CONTINUITY`.

**Evidencia.** RM-017 documentó la migración de 61 conversaciones a ocho instancias. La guía y las pruebas distinguen compartir memoria, abrir un chat y conservar el origen.

- `docs/architecture/character-instances.md`
- `roadmaps/archive/2026/RM-017-instancias-personaje-conversaciones/CLOSEOUT.md`
- `tests/AngelNaira.IntegrationTests/CharacterInstances/CharacterInstanceCognitiveScopeTests.cs` · `SharedInstanceRetrievesMaterialFromBothOriginProfiles` y `SameCharacterDifferentInstancesDoNotShareEpisodicMemory`
- `tests/AngelNaira.IntegrationTests/CharacterInstances/SharedCharacterInstanceTests.cs` · `AssignedProfilesListSameInstanceButOnlyOwnConversations` y `RevokingOneProfileDoesNotRevokeTheOther`
- `roadmaps/open/RM-006-skills-runtime/evidence/estratigrafia/RE-CHARACTER-INSTANCE-PORTABLE.md` · propuesta histórica de portabilidad.

**Cuándo revisarlo.** Si el producto incorpora una operación para dividir o fusionar historias, habrá que precisar qué instancia continúa cada episodio y cómo se conserva su procedencia.
