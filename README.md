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

Una ampliación material del alcance requiere una decisión expresa del human supervisor.

## Desarrollo asistido por IA

El taller utiliza un modelo de trabajo supervisado con responsabilidades explícitas:

- **Human supervisor:** decide el alcance, ejecuta los comandos de terminal, revisa los resultados y acepta cada slice, commit e
  integración.
- **AI coding agent:** propone, implementa y explica los cambios; diseña las comprobaciones; documenta resultados y se detiene en los
  puntos de aprobación establecidos.

El AI coding agent trabaja directamente, sin delegar la implementación en agentes secundarios. La asistencia de IA no sustituye la revisión
humana ni convierte una propuesta en una decisión aprobada.

## Metodología

El desarrollo seguirá un flujo ligero:

```text
Idea → Backlog → Story → Pair → Verificación → Registro
```

El trabajo se dividirá en pocos slices verticales con valor observable. Cada slice deberá definir:

- Objetivo y exclusiones.
- Criterios de aceptación.
- Archivos y capas afectados.
- Rama `feature/NN-nombre-del-slice` propia.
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

La documentación inicial incluye:

- [Especificación del proyecto](docs/01_Gobernance/01_project-specifications.md): objetivos, alcance, requisitos y restricciones.
- [Inicialización del proyecto](docs/02_Development/01_Foundations/01_project-initialization.md): preparación, Git y verificaciones.
- [Guía de evidencias](evidences/README.md): resultados esperados y obtenidos, privacidad, reproducibilidad y trazabilidad.
- [Aprendizajes del proyecto](docs/03_Learnings_Conclusions/01_lessons-learned.md): conclusiones técnicas y metodológicas consolidadas.
- `private/`: encargo, instrucciones iniciales, material interno y documentación no publicable.
- `private/youtube/`: material audiovisual local que pueda prepararse en el futuro.

Las carpetas de código, pruebas y distribución se crearán únicamente cuando un slice autorizado las necesite.

## Instalación y ejecución

Todavía no existen dependencias ni código funcional. Las instrucciones de instalación, desarrollo, compilación y pruebas se añadirán cuando
se seleccionen y validen las herramientas necesarias.

No debe interpretarse la ausencia actual de comandos como una instalación incompleta: la aplicación aún no ha comenzado a implementarse.

## Estrategia Git

El proyecto utiliza un repositorio independiente y una estrategia sencilla:

- `main` contiene únicamente versiones revisadas y aceptadas.
- El backlog aprobado se publica directamente en `main`, sin una rama específica.
- Cada slice funcional se desarrolla en una rama `feature/NN-nombre-del-slice` creada desde el `main` actualizado.
- No se utiliza una rama `develop` ni Git Flow completo.
- La integración en `main` requiere aceptación expresa del human supervisor.
- Los commits y el `push` también requieren autorización.
- El procedimiento completo está en la
  [estrategia Git del workflow](.ai/specific/05_project-workflows.md#5-estrategia-git-para-backlog-y-slices).

La identidad de los commits se configura localmente para no afectar a otros repositorios del entorno de desarrollo.

## Estado actual

Completado:

- Repositorio independiente creado y vinculado con su remoto.
- Repositorio Git local inicializado con rama `main`.
- Documentación inicial publicada en `main`.
- Identidad de commits configurada localmente.
- Permisos de los documentos normalizados y configuración local de Git revisada.
- Sistema mínimo de project governance validado y publicado en `main` mediante el commit `e203cee`: 16 documentos Markdown sin incidencias
  y 2 pruebas de humo superadas.
- Especificación inicial y guía de evidencias validadas y publicadas en `main`.
- Perfil autónomo, workflow por slices y validador reproducible publicados en `main` hasta el commit `dec3a66`.
- Responsabilidades documentales definidas y preparación histórica reconstruida localmente.
- [Backlog funcional](docs/01_Gobernance/02_backlog.md) aprobado por el human supervisor el 2026-12-02.

Pendiente:

- Validación de la alternativa OCR y selección de herramientas.
- Definición y ejecución posterior del primer slice autorizado.

## Project governance

Las instrucciones públicas del repositorio describen el project governance y el development workflow necesarios para colaborar con un AI
coding agent bajo supervisión humana. La coordinación externa y los documentos internos permanecen fuera del repositorio.
