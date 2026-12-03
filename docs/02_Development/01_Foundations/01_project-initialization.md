# Inicialización del proyecto

## Propósito

Este documento registra la preparación comprobada de GymTimer Vision antes del desarrollo funcional. No es un slice vertical ni autoriza
la planificación, implementación o publicación de funcionalidades.

La reconstrucción se apoya en el historial Git local, el repositorio remoto, el estado operativo y las instrucciones originales conservadas
fuera del seguimiento de Git. No reproduce el contenido privado de esas instrucciones.

## Situación inicial

GymTimer Vision nació como un taller independiente para estudiar un recorrido web de OCR local, interpretación determinista de un EMOM y
generación de JSON. Antes de comenzar el desarrollo funcional era necesario preparar:

- Un repositorio Git independiente.
- Una presentación pública del objetivo y sus límites.
- Instrucciones locales para el trabajo supervisado con un AI coding agent.
- Una especificación funcional y una convención de evidencias.
- Separación entre documentación publicable y materiales privados.

No existían código funcional, dependencias de la aplicación, herramientas de build ni una rama de feature aprobada.

## Ubicación y repositorio

El taller se ubicó en `01_WISDOM_TEMPLE/02_NINJA_AI_SYSTEM/02_WORKSHOPS/04_gymtimer-vision/` como repositorio independiente.

Se configuraron:

- Rama estable `main`.
- Remoto público [`JUANLUNABLANCO/gymtimer-vision`](https://github.com/JUANLUNABLANCO/gymtimer-vision).
- Identidad de autor limitada al repositorio local.
- Exclusión de dependencias, resultados generados, secretos y materiales de `private/`.
- Estrategia `feature/*` para futuros slices funcionales, con commits, publicación e integración sujetos a aprobación humana.

## Preparación realizada

### Presentación y control de versiones

La primera fase creó `README.md` y `.gitignore`, conectó el repositorio local con GitHub y normalizó los modos de los documentos. El README
definió el problema, el alcance excluido, la metodología por slices, la estrategia Git y el estado real del taller.

### Gobierno del agente

Se incorporaron `AGENTS.md` y una capa `.ai/` local con:

- Reglas de alcance, autorización, privacidad y cierre.
- Estado operativo y arquitectura resumida.
- Workflow de recepción, inicialización y entrega a planificación funcional.
- Convenciones y validador de Markdown.
- Skill `to-vertical-slices` para Idea, Backlog, Story, Pair, Verificación y Registro.

Posteriormente se formalizó el perfil `standalone-workshop`. El taller conserva su capa genérica reducida, no recibe la sincronización de
los consumidores NAIS completos y no crea memorias diarias por rutina.

### Especificaciones, evidencias y continuidad

Se crearon:

- `docs/01_Gobernance/01_project-specifications.md` como fuente funcional canónica.
- `evidences/README.md` para resultados reproducibles, privacidad y trazabilidad.
- `docs/03_Learnings_Conclusions/01_lessons-learned.md` para aprendizajes consolidados.
- `.ai/specific/03_tasks.md` como punto de continuidad operativa.
- Copias locales de encargos e instrucciones en `private/`, excluidas de Git.

La preparación no creó código, dependencias, carpetas vacías ni documentos de slices no aprobados.

## Herramientas y configuraciones

La preparación utilizó únicamente capacidades necesarias para el gobierno del taller:

- Git y GitHub para control de versiones y publicación.
- Markdownlint para formato documental.
- Un validador local en Python y dos pruebas de humo.
- Un wrapper para ejecutar la validación desde WSL con NVM, Node.js `24.18.1` y el `markdownlint-cli2` compartido.

No se instaló ninguna dependencia funcional de GymTimer Vision. Tesseract.js, la herramienta de build y el framework de pruebas siguen
siendo decisiones pendientes de cada slice autorizado.

## Historial comprobado

El historial de `main` publicado en GitHub contiene esta secuencia:

- `7c36e1b`, 2026-11-30: README y exclusiones iniciales.
- `adf2989`, 2026-11-30: modos de archivos documentales normalizados.
- `e203cee`, 2026-11-30: gobierno mínimo para desarrollo asistido por IA.
- `2798356`, 2026-11-30: especificación y guía de evidencias.
- `c07be76`, 2026-11-30: aprendizajes iniciales.
- `48b41f1`, 2026-12-01: perfil autónomo, identidad y workflow por slices.
- `8ff5c5c`, 2026-12-01: validación Markdown reproducible desde WSL.
- `dec3a66`, 2026-12-01: command supervisado de descubrimiento de skills.
- `780c788`, 2026-12-02: organización documental, routers actualizados y registro de inicialización.

El remoto público y la rama local coincidían en `dec3a66` al comenzar la revisión documental del 2026-12-02. La revisión terminó con
`780c788` publicado en `main` y el working tree limpio.

## Problemas y soluciones

### Modos de archivos

Los documentos iniciales necesitaron normalizar sus modos para evitar cambios ejecutables impropios. La corrección quedó separada en
`adf2989`.

### Validación desde WSL

El wrapper inicial no garantizaba una ejecución reproducible en el entorno previsto. `8ff5c5c` aisló la carga de NVM y fijó el Node
compartido que utiliza Markdownlint, sin adoptar dependencias funcionales para la aplicación.

### Autonomía del taller

La identidad técnica no bastaba para expresar que el taller no debía recibir la baseline genérica completa de OLYMPUS. El perfil
`standalone-workshop` separó identidad y política de gestión.

### Continuidad sin memoria duplicada

Se descartaron memorias diarias locales por rutina. La continuidad se reparte entre `README.md`, `.ai/specific/03_tasks.md`, el backlog
aprobado, el documento del slice activo, las evidencias y los aprendizajes consolidados.

## Verificaciones registradas

Durante la inicialización se registraron estos resultados:

- Dieciséis documentos Markdown sin incidencias.
- Dos pruebas de humo del validador superadas.
- Referencias locales, privacidad y ausencia de nombres internos comprobadas.
- `private/` excluida del seguimiento de Git.
- Revisión del estado Git antes de cada cierre y publicación autorizada.

Los cambios posteriores de gobierno se volvieron a validar antes de publicarse. Esta relación documenta resultados históricos y no
sustituye las validaciones que correspondan a cambios futuros.

## Estado al entregar a planificación

La preparación y el gobierno local están completados. El desarrollo funcional no ha comenzado y no existe un backlog aprobado.

El siguiente paso es aplicar `to-vertical-slices` para proponer pocos slices verticales y recomendar el primero. La propuesta debe
revisarse antes de crear `docs/01_Gobernance/02_backlog.md`. El documento detallado del primer slice solo se crea después de aprobar el
backlog y autorizar el paso a Story. Ninguna de esas aprobaciones autoriza por sí sola la implementación, la creación de ramas, los commits
o la publicación.

## Referencias

- [Visión general](../../../README.md)
- [Especificación funcional](../../01_Gobernance/01_project-specifications.md)
- [Aprendizajes](../../03_Learnings_Conclusions/01_lessons-learned.md)
- [Guía de evidencias](../../../evidences/README.md)
