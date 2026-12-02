# Organización documental del proyecto

## Objetivo

Establecer dónde debe registrarse cada tipo de información durante la preparación, desarrollo, verificación y cierre del proyecto.

Cada documento debe tener una responsabilidad definida para evitar duplicaciones, dispersión y pérdida de contexto.

## 1. Instrucciones y gestión del agente — `.ai/`

Contiene las instrucciones que regulan cómo debe trabajar el agente.

| Ubicación                          | Responsabilidad                                                  |
| ---------------------------------- | ---------------------------------------------------------------- |
| `AGENTS.md`                        | Entrada principal y descubrimiento de instrucciones              |
| `.ai/generic/`                     | Reglas, procedimientos y herramientas generales                  |
| `.ai/specific/`                    | Contexto, arquitectura, reglas y workflows del proyecto          |
| `.ai/specific/03_tasks.md`         | Estado operativo, tareas pendientes, bloqueos y siguiente acción |
| `.ai/specific/04_documentation.md` | Organización documental y responsabilidades                      |
| `.ai/specific/skills/`             | Capacidades especializadas disponibles                           |

`03_tasks.md` es el punto de continuidad operativa del agente.

Debe indicar qué está pendiente, qué se está haciendo y cuál es el siguiente paso, utilizando referencias a `docs/` cuando corresponda.

No debe duplicar el backlog funcional ni contener la documentación detallada de implementación.

## 2. Instrucciones y materiales privados — `private/`

Contiene documentación interna que no debe publicarse.

| Ubicación      | Responsabilidad                                                        |
| -------------- | ---------------------------------------------------------------------- |
| `private/ncc/` | Encargos originales, instrucciones recibidas y comunicaciones internas |

Conservar los originales y su procedencia.

Las instrucciones históricas pueden contener rutas documentales anteriores. No se reescriben: para el trabajo actual prevalecen este
documento y la instrucción operativa más reciente.

La carpeta `private/` debe permanecer excluida del seguimiento de Git.

No trasladar su contenido a documentos públicos sin autorización expresa.

## 3. Documentación del proyecto — `docs/`

Contiene el desarrollo técnico y metodológico del proyecto.

Debe permitir comprender qué se ha construido, por qué se tomaron determinadas decisiones y cómo evolucionó la implementación.

| Ubicación                                       | Responsabilidad                                                             |
| ----------------------------------------------- | --------------------------------------------------------------------------- |
| `docs/project-specifications.md`                | Objetivos, requisitos, restricciones y criterios generales                  |
| `docs/backlog.md`                               | Features, slices previstos, prioridades, dependencias y aceptación resumida |
| `docs/development/`                             | Registro técnico de la construcción y evolución del proyecto                |
| `docs/development/01_project-initialization.md` | Preparación del proyecto antes del desarrollo funcional                     |
| `docs/development/slices/`                      | Definición, ejecución, pruebas y resultados de cada slice funcional         |
| `docs/lessons-learned.md`                       | Aprendizajes técnicos y metodológicos consolidados                          |

### Estructura de referencia

El siguiente árbol es un ejemplo de organización, no una orden de crear archivos o carpetas anticipadamente:

```text
docs/
├── project-specifications.md
├── backlog.md
├── lessons-learned.md
└── development/
    ├── 01_project-initialization.md
    └── slices/
        ├── 01_ocr-local.md
        ├── 02_emom-interpreter.md
        └── 03_integration-validation.md
```

Los nombres y el número de slices son ilustrativos: ZEUS debe proponerlos mediante `to-vertical-slices` y el Ninja aprobarlos.

La inicialización **no es un slice vertical funcional**. Por eso se documenta fuera de `slices/`.

CI/CD u otras capacidades transversales se documentarán en `docs/development/` cuando realmente se incorporen. Solo se crearán subcarpetas
propias si existe contenido suficiente para justificarlas; no se presupone una fase `02_CI-CD/`.

### Backlog

El backlog describe el trabajo funcional previsto.

Debe incluir únicamente los elementos necesarios para planificar y supervisar el desarrollo.

ZEUS propone el backlog mediante la skill `to-vertical-slices`.

El Ninja revisa y aprueba su contenido antes de iniciar la implementación.

Antes de esa aprobación, la propuesta se presenta para revisión y no se convierte automáticamente en `docs/backlog.md`. Una vez
aprobada, el agente registra allí la versión acordada directamente en `main` si la autorización vigente permite modificar archivos. La
[estrategia Git](./05_project-workflows.md#5-estrategia-git-para-backlog-y-slices) determina la secuencia de publicación.

`03_tasks.md` debe enlazar el backlog y reflejar su estado operativo sin reproducirlo.

### Inicialización del proyecto

Documentar la preparación inicial en:

`docs/development/01_project-initialization.md`

Este documento es un registro de preparación, no un slice vertical funcional; su numeración no forma parte de la secuencia de slices.

Debe explicar, utilizando hechos comprobados:

- Situación inicial del proyecto.
- Estructura y ubicación elegidas.
- Herramientas, instalaciones y configuraciones realizadas.
- Inicialización de Git y repositorio remoto.
- Configuración de instrucciones para agentes.
- Documentación y estructura esencial.
- Problemas encontrados y soluciones aplicadas.
- Verificaciones realizadas y resultados.
- Estado final de la preparación.

Registrar comandos relevantes y resultados reales cuando aporten valor para reproducir el procedimiento.

Evitar copiar instrucciones completas que ya estén disponibles en otros documentos.

### Slices funcionales

Documentar cada slice aprobado en un archivo independiente.

Ejemplo:

`docs/development/slices/01_ocr-local.md`

Cada documento debe recoger, según corresponda:

1. Objetivo y valor funcional.
2. Historia de usuario, cuando aporte claridad.
3. Alcance, exclusiones y dependencias.
4. Criterios de aceptación.
5. Decisiones técnicas y alternativas consideradas.
6. Implementación realizada y archivos afectados.
7. Pruebas y verificaciones.
8. Problemas, correcciones y limitaciones.
9. Referencias a evidencias.
10. Resultado y aceptación expresa del Ninja.

Documentar detalladamente solo el slice en preparación o ejecución.

Los slices futuros permanecen descritos brevemente en `docs/backlog.md`.

El archivo del primer slice se crea solo después de aprobar el backlog y autorizar el paso a Story. Aprobar el backlog no autoriza a
implementar código, crear una rama ni iniciar Pair. Tras autorizar Story, el documento se crea en la rama
`feature/NN-nombre-del-slice` correspondiente.

La documentación debe distinguir entre planificación, implementación realizada y resultados verificados.

### Aprendizajes

`docs/lessons-learned.md` recoge conocimientos reutilizables obtenidos durante el proyecto.

No debe convertirse en una copia del historial de cada slice.

Registrar únicamente aprendizajes relevantes y referenciar su origen cuando corresponda.

## 4. Evidencias e informes de verificación — `evidences/`

Contiene las pruebas y resultados que permiten comprobar el cumplimiento de los requisitos.

Debe permitir distinguir lo implementado de lo realmente verificado.

Puede contener, según las necesidades del proyecto:

- Resultados de pruebas automáticas.
- Resultados de pruebas manuales.
- Capturas o registros autorizados.
- Entradas y salidas esperadas y obtenidas.
- Mediciones de rendimiento.
- Evidencias de privacidad y seguridad.
- Informes de verificación y cierre.
- Limitaciones, fallos y criterios pendientes.

Cada evidencia debe identificar, cuando corresponda:

- Qué requisito o criterio comprueba.
- Cómo se realizó la prueba.
- Entorno y condiciones relevantes.
- Resultado esperado.
- Resultado obtenido.
- Fecha y referencia al slice correspondiente.

No presentar resultados declarados por el agente como verificaciones independientes.

No publicar fotografías privadas, credenciales ni materiales internos.

## 5. Retorno a NCC

ZEUS documenta el trabajo técnico en el propio proyecto OLYMPUS.

Cuando sea necesario informar al Monje, prepara un resumen respaldado por la documentación y las evidencias existentes.

El informe debe identificar:

- Proyecto y encargo de referencia.
- Trabajo realizado.
- Slices y estado de aceptación.
- Requisitos cumplidos, fallidos o pendientes.
- Pruebas y evidencias disponibles.
- Decisiones y problemas relevantes.
- Estado actual y siguiente acción.

Conservar el informe de verificación o cierre en `evidences/`, cuando corresponda.

El Ninja comunica el resultado al Monje mediante el canal acordado.

ZEUS no modifica directamente NCC ni duplica allí la documentación técnica.

## 6. README principal

`README.md` es la presentación pública del proyecto.

Debe permitir a un desarrollador o reclutador identificar:

- Qué problema aborda el proyecto.
- Qué funcionalidades se han desarrollado.
- Qué tecnologías se han utilizado.
- Cómo ejecutar o comprobar el resultado, cuando exista.
- Dónde consultar la arquitectura, el desarrollo y las evidencias.
- Qué permanece pendiente.

Mantenerlo breve y actualizado mediante enlaces a los documentos correspondientes.

No utilizarlo como diario de desarrollo ni como copia del backlog.

## 7. Principios de mantenimiento

1. Una responsabilidad por documento.
2. Una fuente de verdad para cada información.
3. Reutilizar documentos existentes antes de crear otros.
4. Registrar únicamente hechos, decisiones y resultados identificables.
5. Mantener separadas instrucciones, planificación, ejecución y evidencias.
6. Utilizar enlaces relativos y comprobar que resuelven correctamente.
7. Aplicar las convenciones Markdown vigentes del proyecto.
8. Respetar los límites de privacidad y publicación.
9. Solicitar autorización antes de cambios no cubiertos por el encargo.

La documentación debe crecer en proporción al trabajo real, no anticiparse mediante estructuras vacías.

## 8. Lectura y aplicación

Antes de planificar o documentar una nueva etapa, ZEUS debe consultar este documento para identificar la ubicación adecuada.

Antes de crear un archivo, comprobar si existe otro documento con la misma responsabilidad.

La skill `to-vertical-slices` gobierna la planificación y ejecución funcional.

Este documento gobierna únicamente la ubicación y organización de su documentación.

El encargo aprobado y las reglas de autoridad prevalecen sobre cualquier convención documental.
