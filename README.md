# GymTimer Vision

GymTimer Vision es un taller de aprendizaje y experimentación con inteligencia artificial aplicada al desarrollo web. Su objetivo es
construir progresivamente una aplicación capaz de reconocer texto en fotografías de pizarras de gimnasio, interpretar configuraciones
temporales expresamente soportadas y generar resultados estructurados en JSON.

El proyecto prioriza la comprensión, la trazabilidad y el control humano. No es un producto comercial ni una aplicación terminada.

## Problema

Las pizarras de gimnasio combinan texto, abreviaturas y configuraciones temporales que una persona debe interpretar antes de preparar un
entrenamiento. El taller estudia si una aplicación web puede convertir una fotografía real en información estructurada sin enviar la imagen
a un servicio externo.

El recorrido previsto separa dos responsabilidades:

```text
fotografía → OCR local → texto reconocido → reglas TypeScript → JSON validado
```

- El OCR es una capacidad probabilística y puede producir resultados correctos, parciales o incorrectos.
- El intérprete aplica reglas deterministas, comprensibles y comprobables.
- La integración debe permitir localizar si un fallo pertenece al OCR, al intérprete o al recorrido completo.

## Objetivo del taller

La aplicación deberá permitir, cuando los slices correspondientes estén implementados y aceptados:

- Abrir la web desde Chrome en el teléfono de referencia.
- Seleccionar y mostrar una fotografía de la galería.
- Ejecutar el OCR dentro del navegador.
- Mostrar el texto reconocido.
- Interpretar al menos un formato sencillo y expresamente soportado.
- Generar y validar un JSON estructurado.
- Identificar datos desconocidos, ambiguos o erróneos sin inventar información.

Tesseract.js es un candidato inicial que deberá validarse antes de adoptarlo. Todavía no se ha seleccionado el conjunto definitivo de
herramientas, dependencias o pruebas.

## Alcance excluido

El taller no incluye actualmente:

- Un cronómetro funcional.
- Usuarios, autenticación o pagos.
- Una base de datos o un historial de fotografías.
- Una aplicación móvil nativa.
- Inferencia de imágenes en el servidor.
- Una API externa de inteligencia artificial.
- Arquitectura SaaS, RAG, bases vectoriales o infraestructura de GPU.
- Entrenamiento o ajuste fino de modelos.

Una ampliación material del alcance requiere una decisión expresa del Ninja.

## Desarrollo asistido por IA

El taller utiliza un modelo de trabajo supervisado entre el Ninja y ZEUS:

- **Ninja:** decide el alcance, ejecuta los comandos de terminal, revisa los resultados y acepta cada slice, commit e integración.
- **ZEUS:** propone, implementa y explica los cambios; diseña las comprobaciones; documenta resultados y se detiene en los puntos de
  aprobación establecidos.

ZEUS trabaja directamente, sin delegar la implementación en otros agentes. La asistencia de IA no sustituye la revisión humana ni convierte
una propuesta en una decisión aprobada.

## Metodología

El desarrollo seguirá un flujo ligero:

```text
Idea → Backlog → Story → Pair → Verificación → Registro
```

El trabajo se dividirá en pocos slices verticales con valor observable. Cada slice deberá definir:

- Objetivo y exclusiones.
- Criterios de aceptación.
- Archivos y capas afectados.
- Rama `feature/*` propia.
- Pruebas y evidencias.
- Revisión y aceptación expresa antes de iniciar el siguiente slice.

Las decisiones, comandos relevantes, problemas, correcciones y aprendizajes se registrarán brevemente junto al slice correspondiente. TDD
se utilizará cuando aporte valor, no como una ceremonia obligatoria.

## Calidad, pruebas y evidencias

La calidad se comprobará en tres niveles:

- **OCR:** fotografías autorizadas y contraste manual entre la imagen y el texto obtenido.
- **Intérprete:** entradas de texto controladas y resultados JSON esperados.
- **Integración:** recorrido completo desde la fotografía hasta el JSON.

Las comprobaciones automáticas y manuales se identificarán por separado. Un JSON sintácticamente válido no demuestra por sí solo que la
interpretación sea correcta.

Las evidencias publicables se conservarán en `evidences/` cuando esa carpeta sea autorizada y creada. Las fotografías reales, capturas con
datos sensibles y documentos internos permanecerán en `private/`, excluida de Git. Ninguna fotografía se publicará sin autorización.

## Estructura prevista

La estructura se creará de forma incremental. No se generarán carpetas vacías por anticipado.

```text
gymtimer-vision/
├── src/         # Código fuente de la aplicación
├── tests/       # Pruebas ejecutables y fixtures autorizados
├── docs/        # Especificaciones y registro de slices
├── evidences/   # Resultados publicables y trazables
├── private/     # Material local excluido de Git
└── dist/        # Salida generada de la aplicación
```

La documentación inicial prevista incluye:

- `docs/project-specifications.md`: objetivos, alcance, requisitos, restricciones y decisiones pendientes.
- `evidences/README.md`: reglas para registrar resultados, privacidad y trazabilidad.
- `private/ncc/`: copia operativa del encargo, instrucciones iniciales y retorno para NCC.
- `private/youtube/`: material audiovisual local que pueda prepararse en el futuro.

Estas rutas todavía no forman parte del repositorio y se crearán únicamente en las fases autorizadas.

## Instalación y ejecución

Todavía no existen dependencias ni código funcional. Las instrucciones de instalación, desarrollo, compilación y pruebas se añadirán cuando
se seleccionen y validen las herramientas necesarias.

No debe interpretarse la ausencia actual de comandos como una instalación incompleta: la aplicación aún no ha comenzado a implementarse.

## Estrategia Git

El proyecto utiliza un repositorio independiente y una estrategia sencilla:

- `main` contiene únicamente versiones revisadas y aceptadas.
- Cada slice funcional se desarrolla en una rama `feature/*`.
- No se utiliza una rama `develop` ni Git Flow completo.
- La integración en `main` requiere aceptación expresa del Ninja.
- Los commits y el `push` también requieren autorización.

La identidad de los commits se configura localmente en este repositorio para no afectar a otros proyectos de OLYMPUS.

## Estado actual

Completado:

- Ubicación independiente acordada dentro de los talleres de NAIS.
- Repositorio Git local inicializado con rama `main`.
- Repositorio remoto vacío vinculado a la cuenta GitHub acordada.
- Identidad de commits configurada localmente.
- README y reglas iniciales de exclusión preparados para revisión.

Pendiente:

- Revisión, primer commit y publicación de esta inicialización.
- Incorporación del sistema mínimo de instrucciones IA.
- Creación de la especificación inicial y las normas de evidencias.
- Validación de la alternativa OCR y selección de herramientas.
- Definición y ejecución del primer slice funcional.

## Relación con NAIS

GymTimer Vision pertenece al área de [talleres del Ninja AI System](../README.md). Sus resultados podrán aportar aprendizajes y evidencias a
NAIS, pero no se convertirán automáticamente en reglas o arquitectura común sin una revisión posterior.

La documentación general del sistema se encuentra en el [README de NAIS](../../README.md).
