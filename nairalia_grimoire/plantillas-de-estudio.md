# Plantillas de estudio de la Baraja

Estos moldes sirven para editar cartas. Para proponer una pieza operativa, partí de la [plantilla de contrato](../../.agents/nyamagia/templates/contract.md) o de la específica de [realema](../../.agents/nyamagia/templates/realema.md), [tesela](../../.agents/nyamagia/templates/tesela.md), [receta](../../.agents/nyamagia/templates/recipe.md) o [revisión](../../.agents/nyamagia/templates/review.md). La carta conserva la fuente del acuerdo y su estado.

## Carta

Copiá este objeto al catálogo editorial que corresponda. Usá un ID estable y una pregunta que puedas contestar sin dar vuelta la carta. Para una entrada del registro, agregá `"pieza": "ID-EXACTO"` y copiá su ruta del registro. Las fichas complementarias usan una fuente pública y pueden apuntar a una sección.

```json
{
  "id": "nombre-estable",
  "grupo": "Conceptos",
  "nombre": "Nombre visible",
  "pregunta": "¿Qué decidirías en esta situación?",
  "sentido": "La respuesta en una o dos frases.",
  "ejemplo": "Un caso donde se vea esa decisión.",
  "nota": "El límite que podrías olvidar al aplicarla.",
  "fuente": "ruta/a/la/fuente.md#sección"
}
```

El frente lleva nombre, familia y pregunta. El dorso lleva idea, ejemplo y alcance. En una carta del Mosaico, agregá `codigo` con `ruta` y un `fragmento` literal que se pueda verificar. Si el texto excede el espacio al generar el PDF, acortá la redacción y volvé a probar. El número de carta une ambas caras.

## Invocacion

```markdown
Nombre e invocación exacta:
Raíz del nombre y parte inventada:
Cuándo la usaría (pregunta del frente):
Qué transforma y qué entrega:
Quién autoriza la acción:
Ejemplo que se pueda decir en voz alta:
Qué cambia respecto de la forma base:
Fuente, sección y estado:
```

## Recorrido

```markdown
Nombre de la fórmula o del workflow:
Situación inicial:
Tramo 1 — quién actúa, qué recibe y qué entrega:
Tramo 2 — qué verifica antes de seguir:
Qué decisión sigue en manos de la persona:
Cuándo termina y qué evidencia queda:
Un caso donde corresponde detenerse:
Fuentes de los tramos y estado:
```

## Oficio

```markdown
Nombre y familia (rol, skill, traducción o adaptador):
Trabajo concreto o perspectiva que aporta:
Quién entrega la entrada y quién usa la salida:
Fuente canónica:
Ruta del adaptador o la traducción, si corresponde:
Qué comprobar desde la herramienta que lo invoca:
Alcance de los permisos y ejemplo:
```

## Procedencia

```markdown
Nombre recordable:
Pregunta que responde:
Fuente y quién puede mantenerla:
Estado (documentado, en investigación o reemplazado):
Ejemplo respaldado por la fuente:
Qué falta comprobar o cuál fue la sucesora:
Ruta de la evidencia:
```
