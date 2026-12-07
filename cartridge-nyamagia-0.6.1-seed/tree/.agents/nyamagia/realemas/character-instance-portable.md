---
id: RE-CHARACTER-INSTANCE-PORTABLE
kind: realema
maturity: seed
status: active
version: 0.2.0-an
---

# Instancia de personaje portable

**Concept.** Una `CharacterInstance` es el sujeto durable que puede viajar como
cartucho. Los perfiles son actores/procedencias asignables dentro del mundo de
una única dueña, no dueños separados de la instancia. Al importar se crea una
identidad técnica local y cada actor histórico se vincula explícitamente a un
perfil local existente o nuevo.

**Reality being shaped.** Conversaciones, eventos y sedimento simbólico conservan
su atribución a la instancia y sus nombres/textos históricos. World, ids de
instancia, conversaciones y perfiles son referencias técnicas locales que se
planifican mediante un mapa; no se sustituyen palabras dentro de recuerdos. El
modelo termina en el cartucho de personaje: Knowledge sigue siendo otro artefacto.

**Will and authority.** La persona autenticada controla la instalación y todos
sus perfiles. Puede decidir importar, rechazar o asignar cada actor slot a un
perfil local; el cartucho y los nombres históricos no deciden esa asociación.
Un perfil expresa desde qué actor se participó, no una segunda propiedad del
mundo. La falta o ambigüedad de un binding se expresa como plan incompleto o
rechazado, nunca como inferencia por nombre.

**Observable condition.** Dos instancias del mismo `CharacterId` mantienen ids y
scopes distintos. Un dry-run sin bindings explícitos queda incompleto; con un
perfil existente y otro creado produce ids locales nuevos sin alterar los
`SourceProfileRef` ni `HistoricalDisplayName`. Contraejemplo: copiar la identidad
portable como id local o asociar `the human` por coincidencia de nombre viola el
concepto aunque el archivo pueda descomprimirse.

**Origin and maturity.** Surge de RM-020 y de su implementación parcial de
export/inspection/import planning. La distinción durable ya está observada en
dominio y tests; el round-trip completo permanece pendiente, por eso este
realema conserva la madurez `seed`. RM-020 sigue a cargo de verificar la rehidratación completa.

**Relationships.** `docs/architecture/character-instances.md` documenta la
distinción; `CharacterInstance` la implementa; `CharacterCartridgeImportPlanner`
modela la reasignación; sus tests la evidencian y desafían inferencias implícitas.
RM-020 gobierna el resultado de producto. Estas relaciones describen evidencia:
no autorizan activar el realema ni ejecutar una importación.

**Revision question.** Revisar, fusionar o dividir el concepto cuando el import
atómico cierre el round-trip, si Knowledge pasa a pertenecer a una instancia, o
si Angel Naira incorpora múltiples cuentas/propietarias dentro de un mundo.

## Evidence ledger

```json
{
  "schema": "angelnaira.realema-evidence/v1",
  "layers": {
    "stable_docs": [
      {
        "path": "docs/architecture/character-instances.md",
        "quote": "identifica al sujeto persistido que la usa dentro de un mundo. Dos instancias",
        "claim": "La documentación estable distingue la plantilla del sujeto durable y permite instancias hermanas aisladas."
      }
    ],
    "implementation": [
      {
        "path": "src/AngelNaira.Domain/CharacterInstances/CharacterInstance.cs",
        "quote": "public sealed class CharacterInstance",
        "claim": "El sujeto durable existe como entidad propia con mundo, personaje base y asignaciones."
      },
      {
        "path": "src/AngelNaira.Infrastructure/Portability/CharacterCartridgeImportPlanner.cs",
        "quote": "public sealed class CharacterCartridgeImportPlanner",
        "claim": "El receptor construye un mapa local en dry-run antes de escribir."
      },
      {
        "path": "tests/AngelNaira.Domain.Tests/CharacterInstances/CharacterInstanceTests.cs",
        "quote": "TwoInstancesOfSameCharacterHaveDifferentIdsAndScopes",
        "claim": "La frontera entre instancias hermanas posee una prueba ejecutable."
      },
      {
        "path": "tests/AngelNaira.Infrastructure.Tests/Portability/CharacterCartridgeImportPlannerTests.cs",
        "quote": "PlanAsync_UnboundActors_RemainsIncompleteAndDoesNotInferByName",
        "claim": "La portabilidad rechaza inferir perfiles por nombres históricos."
      }
    ],
    "history": [
      {
        "path": "roadmaps/open/RM-020-cartuchos-portables-artefactos/README.md",
        "quote": "una instancia de personaje como “cartucho” autocontenido",
        "claim": "RM-020 explicita la unidad portable y separa Knowledge y workspaces."
      },
      {
        "commit": "eb7e03b75aad01711037bf7f55e488694c28214c",
        "quote": "planificar bindings",
        "claim": "Git conserva el corte que agregó el mapa explícito antes del import."
      }
    ]
  },
  "contradictions": [
    "RM-020 conserva el objetivo de round-trip, pero el importador actual sólo planifica y el roadmap está pausado.",
    "Knowledge ya es portable pero sigue scoped al personaje base o _general, no a CharacterInstance."
  ],
  "limits": [
    "Una instancia y sus perfiles pertenecen al mundo de una única cuenta; no modela copropiedad ni tenants separados.",
    "El backfill no autoriza importar, activar el realema ni reescribir textos históricos.",
    "Los ids técnicos se remapean; nombres, mensajes, recuerdos y documentos históricos se conservan."
  ]
}
```

