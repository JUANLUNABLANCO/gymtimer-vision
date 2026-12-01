# Catálogo de skills específicas de GymTimer Vision

## Propósito

Registrar las skills cuyo origen canónico está dentro de este taller. Este catálogo permite que OLYMPUS las descubra sin convertirlas
automáticamente en capacidades genéricas ni copiarlas a otros proyectos.

## Skills disponibles

### `to-vertical-slices`

- **Función:** convertir un encargo aprobado en pocos slices verticales verificables y acompañar, uno por uno, su planificación, ejecución,
  verificación y registro supervisados.
- **Propietario:** GymTimer Vision.
- **Ámbito:** talleres o proyectos pequeños que necesiten un ciclo completo y ligero sin gestor de tickets ni cadena de agentes.
- **Ruta real:** `.ai/specific/skills/to-vertical-slices/SKILL.md`.
- **Estado:** disponible localmente; su reutilización fuera del taller requiere adaptación y aprobación.

## Diferencia respecto a capacidades existentes

- `create-feature` y `execute-feature`, del Visualizer, trabajan sobre el contrato documental y la ejecución de features de ese proyecto.
- `sk004-pmv-user-story-slicer` a `sk007-pmv-feature-verifier` forman una cadena PMV especializada y separan responsabilidades entre varias
  skills.
- `to-vertical-slices` ofrece un único recorrido ligero para un taller supervisado. No sustituye esas capacidades ni debe copiarse a Factory
  sin decidir antes si el proyecto necesita el flujo ligero o la cadena especializada.

## Mantenimiento

Aplicar `create-new-skill` antes de añadir otra skill. Actualizar este catálogo y marcar `new_skill_created: true` en `.ai/project.yaml`
solo después de que la nueva capacidad y su documentación sean válidas.
