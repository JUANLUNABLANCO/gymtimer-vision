---
name: to-vertical-slices
description: >
  Convertir un encargo aprobado, conversación o especificación de software en funcionalidades, historias y pocos slices verticales
  verificables; preparar y acompañar la ejecución supervisada de un slice por vez. Utilizar después de revisar el encargo y el estado del
  proyecto, cuando haya que planificar, concretar, ejecutar o cerrar un incremento funcional.
---

# To Vertical Slices

## Objetivo

Convertir una necesidad de software en entregas funcionales pequeñas, comprobables y supervisadas, conservando los requisitos y las
decisiones aprobadas.

La skill cubre **planificación por slices, ejecución supervisada, verificación y registro**. La **recepción del encargo e inicialización del
proyecto** se rigen por [`05_project-workflows.md`](../../05_project-workflows.md).

El encargo aprobado prevalece en alcance y entregables. Las reglas de autorización vigentes prevalecen en cada paso.

## Activación y fuentes

Usar esta skill cuando el responsable solicite descomponer un encargo en funcionalidades, historias o slices; preparar el siguiente slice; o
acompañar su implementación y cierre.

Antes de proponer un plan:

1. Leer el encargo vigente y separar decisiones aprobadas, hipótesis y asuntos pendientes.
2. Consultar las reglas de autoridad y documentación aplicables de `AGENTS.md` y `.ai/`.
3. Consultar la [organización documental](../../04_documentation.md) antes de proponer o crear documentos.
4. Revisar la arquitectura, el código y el estado de tareas **solo en la medida necesaria**.
5. Confirmar si la preparación del proyecto ya está aceptada. Si no lo está, volver al workflow de inicialización.

La skill **no requiere** gestor de tickets, servicio externo, plantilla adicional ni configuración propia. Usar las herramientas ya
existentes del proyecto.

## Conceptos

- **Feature:** capacidad que necesita el producto.
- **Historia de usuario:** necesidad y resultado deseado desde la perspectiva del usuario, cuando aporte claridad.
- **Slice vertical:** incremento pequeño, demostrable y verificable que recorre las capas necesarias de extremo a extremo.
- **Tarea:** acción concreta de implementación o verificación que contribuye al slice.

No llamar _slice vertical_ a una fase puramente horizontal, como «hacer toda la interfaz» o «crear toda la base de datos». Una prueba
técnica aislada puede ser necesaria para reducir riesgos, pero debe identificarse como experimento, no como slice funcional.

## Procedimiento

### 1. Idea — Comprender el encargo

- Identificar el problema, el usuario, el resultado esperado, las restricciones y las exclusiones.
- Conservar los requisitos originales; señalar lagunas relevantes sin inventar decisiones.
- Usar referencias precisas a documentos existentes, indicando cuándo consultarlos.

**Cierre:** se puede explicar el objetivo y los límites sin contradicciones materiales ocultas.

### 2. Backlog — Proponer pocos slices

- Identificar las features necesarias para cumplir el encargo.
- Proponer el menor conjunto razonable de slices con resultados observables de extremo a extremo.
- Indicar para cada slice: resultado, valor, dependencias, riesgos y orden sugerido.
- Priorizar riesgos que deban comprobarse pronto, sin sacrificar la utilidad de cada entrega.
- Separar preparaciones técnicas o experimentos de los slices funcionales.
- Presentar el backlog a Ninja para revisión. **No asumir aprobación por haber propuesto el desglose.**

**Cierre:** existe una propuesta revisable, con dependencias explícitas y sin trabajo ajeno al encargo.

### 3. Story — Concretar únicamente el siguiente slice

Una vez aprobado el backlog, detallar **solo el próximo slice**:

- **Resultado:** comportamiento observable y valor para el usuario.
- **Historia:** «Como [usuario], quiero [capacidad] para [resultado]», solo si es útil.
- **Incluido / excluido:** frontera funcional del incremento.
- **Dependencias:** qué necesita estar listo y cómo se comprobará.
- **Criterios de aceptación:** condiciones concretas, verificables y suficientemente completas.
- **Pruebas:** casos positivos, negativos y restricciones relevantes, como privacidad o rendimiento.
- **Implementación propuesta:** archivos afectados, enfoque mínimo, dependencias justificadas y riesgos.
- **Aprendizaje:** conocimientos técnicos que se pretende adquirir o contrastar, cuando sea un taller.
- **Git y comandos:** rama propuesta, directorio, comando, finalidad, efecto esperado y riesgos relevantes.

Si un criterio no puede verificarse, reformularlo o dejar la incertidumbre expresamente identificada.

**Cierre:** Ninja dispone de información suficiente para aprobar o corregir el slice antes de modificar el proyecto.

### 4. Pair — Implementar con supervisión

- Solicitar la autorización requerida antes de comenzar y antes de operaciones no cubiertas por ella.
- Implementar en pasos pequeños, con un resultado verificable por paso.
- El agente propone cambios y comandos; Ninja controla los comandos de terminal y los commits según las reglas vigentes.
- Aplicar la [estrategia Git canónica](../../05_project-workflows.md#5-estrategia-git-para-backlog-y-slices): `main` estable y una rama
  `feature/NN-nombre-del-slice` por slice.
- Mantener el alcance del slice. Presentar cambios de alcance o nuevas dependencias para decisión humana.

**Cierre:** la implementación propuesta está realizada dentro de las autorizaciones y puede someterse a pruebas.

### 5. Verificación — Demostrar resultados

- Ejecutar las comprobaciones pertinentes y registrar sus resultados reales.
- Contrastar **todos** los criterios de aceptación; incluir casos negativos cuando correspondan.
- Diferenciar: prueba no ejecutada, prueba fallida, prueba superada y aceptación humana.
- Registrar defectos y límites detectados; no declarar completado un slice con criterios incumplidos.
- Presentar resultados y evidencias a Ninja para su aceptación o devolución.

**Cierre:** los criterios están contrastados con evidencias y existe decisión explícita de aceptación o corrección.

### 6. Registro — Dejar continuidad sin duplicaciones

- Aplicar la [organización documental](../../04_documentation.md) y sus puertas de aprobación.
- Actualizar el estado del trabajo y la siguiente acción en el archivo de tareas vigente.
- Registrar decisiones y problemas técnicos en el documento del slice, si existe.
- Guardar evidencias reproducibles en la ubicación acordada.
- Consolidar aprendizajes reutilizables en el documento de aprendizajes existente, si corresponde.
- Mantener el `README.md` como resumen y punto de entrada, no como copia de todo el historial.
- Mostrar los cambios previstos para Git. Solicitar aprobación antes de commit, push o integración.

**Cierre:** otro agente puede retomar el trabajo desde las fuentes existentes sin reconstruir la conversación.

## Presentación mínima del backlog

Para cada slice propuesto, incluir únicamente:

| Campo        | Contenido                                 |
| ------------ | ----------------------------------------- |
| Slice        | Nombre breve y orden propuesto            |
| Resultado    | Comportamiento demostrable                |
| Dependencias | Condiciones previas reales                |
| Aceptación   | Cómo comprobar que aporta lo prometido    |
| Riesgos      | Incertidumbres que puedan afectar al plan |

No convertir automáticamente cada slice o tarea en un ticket, archivo o rama. Crear únicamente los elementos aprobados que realmente
necesite el proyecto.

## Autoridad, privacidad y publicación

- El agente **propone** el backlog, el plan técnico, los comandos y las pruebas; Ninja **aprueba**.
- No ejecutar instalaciones, comandos Git ni cambios no autorizados.
- No iniciar el siguiente slice hasta que el anterior haya sido revisado y Ninja autorice continuar.
- Mantener fuera del repositorio público datos privados, encargos internos y recursos no autorizados.
- Publicar para portfolio solo código, metodología, resultados y evidencias autorizados.
- Conservar el original de cualquier encargo; las revisiones deben quedar identificadas.
- No crear skills, agentes, workflows o infraestructura adicionales para completar una plantilla.

## Resultado esperado al invocar la skill

- **Si se solicita planificación:** propuesta de backlog y recomendación del primer slice; esperar revisión.
- **Si se solicita concretar un slice:** historia opcional, alcance, aceptación, pruebas, archivos y riesgos; proponer los comandos y
  esperar autorización.
- **Si se autoriza implementar:** cambios acotados, pruebas reales, evidencias, registro y propuesta de cierre.

El trabajo termina cuando se alcanza el cierre de la fase autorizada, no cuando el agente considera conveniente avanzar.
