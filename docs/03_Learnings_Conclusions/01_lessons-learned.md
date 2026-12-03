# Aprendizajes del proyecto — GymTimer Vision

**Proyecto:** GymTimer Vision  
**Inicio:** 2026-11-30  
**Objetivo:** Registrar aprendizajes técnicos y metodológicos consolidados durante el desarrollo del taller.

## 1. Propósito

Documentar conocimientos, problemas, soluciones y decisiones que puedan reutilizarse en futuros proyectos y talleres.

Este documento recoge aprendizajes consolidados, no el historial detallado de ejecución.

La información se distribuye de la siguiente manera:

- `docs/03_Learnings_Conclusions/01_lessons-learned.md`: aprendizajes consolidados del proyecto.
- `docs/02_Development/02_Slices/`: ejecución, decisiones, incidencias y soluciones de cada slice.
- `evidences/`: resultados verificables que respaldan o contradicen las conclusiones.
- `README.md`: presentación y enlaces a la documentación, sin duplicar contenido.
- `.ai/specific/03_tasks.md`: estado operativo y próximas acciones.

---

## 2. Sesión del 2026-11-30 — Inicialización del taller

### 2.1. Git y control de versiones

**Aprendizaje:** separar la inicialización de un proyecto en commits funcionalmente diferenciados facilita su revisión.

Se completaron tres commits:

1. Inicialización del repositorio Git, `README.md` y `.gitignore`.
2. Incorporación del sistema de instrucciones para agentes: `AGENTS.md`, `.ai/` y configuración Markdown.
3. Creación de la estructura documental y los archivos esenciales del taller.

**Conclusión:**

- Cada commit debe representar un cambio coherente y verificable.
- El responsable humano mantiene el control de los commits, publicaciones e integraciones.
- La inicialización puede servir como referencia para futuros talleres.
- No es necesario introducir Git Flow completo cuando basta con `main` y ramas `feature/*`.

### 2.2. Git sobre WSL y NTFS

**Problema detectado:**

Git identificaba diferencias de permisos en archivos del repositorio ubicado en `/mnt/e/`.

Los archivos `README.md` y `.gitignore` estaban registrados con permisos `100644`, mientras que WSL los interpretaba como `100755`.

**Solución:**

Configurar el repositorio para ignorar diferencias de permisos del sistema de archivos:

`git config --local core.fileMode false`

**Aprendizaje:**

- Las diferencias de permisos no implican necesariamente modificaciones del contenido.
- Conviene comprobar `git diff --summary` antes de modificar archivos o realizar commits.
- `core.fileMode=false` evita detectar cambios de permisos del directorio de trabajo.
- Esta configuración no cambia los permisos reales ni reescribe el historial de Git.
- Los archivos que deban ser ejecutables pueden marcarse explícitamente mediante `git update-index --chmod=+x`.

**Conclusión:** no modificar el historial publicado para resolver un problema local de detección de permisos.

### 2.3. KISS no significa eliminar capacidades útiles

**Problema detectado:**

La primera propuesta de `.ai/` trasladaba más infraestructura de la necesaria. La simplificación posterior debía conservar las capacidades
que ya habían demostrado utilidad sin mantener mecanismos desproporcionados para este taller.

Se conservaron el validador Markdown y la obligación de revisar referencias. La skill extensa de integridad referencial se retiró y su
comportamiento esencial quedó expresado como una regla directa en `AGENTS.md`.

**Aprendizaje:**

- Simplificar consiste en eliminar complejidad innecesaria, no funcionalidades justificadas.
- Antes de sustituir herramientas existentes, comprobar qué problemas resuelven.
- Una regla directa puede sustituir una herramienta extensa cuando conserva el control necesario.
- Evitar copiar sistemas completos sin revisar su aplicabilidad al proyecto.

**Conclusión:** conservar las capacidades necesarias y comprobables, sin trasladar automáticamente toda la infraestructura de otros
talleres.

### 2.4. Separación entre documentación pública y privada

**Decisión:**

Mantener las instrucciones internas y los documentos del sistema externo de coordinación en `private/`.

Esta carpeta debe permanecer excluida del repositorio público mediante `.gitignore`.

**Aprendizaje:**

- La documentación pública debe explicar el proyecto y su metodología sin depender de información interna.
- Los nombres y referencias de sistemas internos deben revisarse antes de publicar.
- Las instrucciones históricas deben conservar su procedencia.
- `.gitignore` no protege archivos que ya hayan sido incorporados al historial de Git.
- Las instrucciones privadas no deben duplicarse innecesariamente en la documentación pública.

**Conclusión:** separar información publicable, documentación técnica e instrucciones operativas privadas.

### 2.5. Memoria de agentes y continuidad documental

**Decisión:**

No crear inicialmente `.ai/specific/memory/` ni archivos históricos de memoria específicos del agente.

La continuidad se mantiene utilizando los documentos existentes.

**Aprendizaje:**

- `README.md` explica la identidad y situación general del proyecto.
- `.ai/specific/03_tasks.md` identifica el estado operativo y el siguiente trabajo.
- `docs/02_Development/02_Slices/` conserva la evolución y los resultados de cada implementación.
- `docs/03_Learnings_Conclusions/01_lessons-learned.md` concentra los aprendizajes consolidados.
- `evidences/` conserva los resultados verificables.

**Conclusión:** un agente no necesita duplicar toda la información para recuperar el contexto; necesita localizar las fuentes adecuadas.

Solo se añadirá un mecanismo específico de memoria si aparece una necesidad que la documentación existente no resuelva.

### 2.6. Markdown como formato documental obligatorio

**Problema detectado:**

Algunas instrucciones se entregaron inicialmente como texto plano, lo que obligó a reformatearlas manualmente.

**Decisión:**

Toda documentación e instrucción destinada a archivos `.md` se redactará directamente en Markdown válido.

**Reglas:**

- Utilizar encabezados Markdown: `#`, `##` y `###`.
- Utilizar listas correctamente estructuradas.
- Escribir rutas, comandos y nombres de archivos entre backticks.
- Respetar el máximo de 140 caracteres por línea.
- Evitar encabezados simulados con negritas que provoquen `MD036`.
- Evitar barras invertidas innecesarias.
- Comprobar el resultado con las reglas de `markdownlint`.

**Conclusión:** la documentación debe entregarse lista para utilizar, sin requerir correcciones manuales de formato.

### 2.7. Instrucciones históricas frente a documentación operativa

**Decisión:**

Conservar en `private/` las instrucciones entregadas al AI coding agent, identificadas por fecha y finalidad.

No generar automáticamente un documento por cada día de trabajo.

**Aprendizaje:**

- Los documentos originales conservan el encargo y su contexto histórico.
- Las nuevas instrucciones deben contener únicamente cambios, objetivos o autorizaciones relevantes.
- El seguimiento ordinario corresponde a `.ai/specific/03_tasks.md` y `docs/02_Development/02_Slices/`.
- No repetir en cada sesión las reglas que ya están definidas en `AGENTS.md` y `.ai/`.

**Conclusión:** separar las instrucciones históricas del estado operativo evita duplicaciones y contradicciones.

### 2.8. Inicialización reutilizable de talleres

**Observación:**

GymTimer Vision ha completado una preparación estructurada en tres fases:

1. Repositorio y control de versiones.
2. Sistema local de instrucciones para agentes.
3. Documentación, evidencias y estructura esencial.

**Aprendizaje:**

Esta preparación constituye una primera referencia para inicializar otros talleres.

Es necesario distinguir dos capas:

- **Genérica:** Git, instrucciones para agentes, validación, documentación, evidencias y control humano.
- **Específica:** objetivos, requisitos, tecnologías, restricciones y criterios de aceptación de cada proyecto.

**Limitación:**

La metodología todavía no se ha validado mediante la ejecución completa de un slice funcional.

**Conclusión:** tratar la estructura actual como candidata reutilizable, no como una plantilla definitiva.

---

## Organización documental estandarizada de proyectos

**Reutilizable:** Sí

### Contexto

La documentación de GymTimer Vision se reorganizó para que cada tipo de información tenga una ubicación predecible y una ruta de navegación
explícita.

### Aprendizaje

Una estructura documental pequeña resulta más fácil de mantener cuando separa gobierno, desarrollo y aprendizaje mediante carpetas
numeradas. Cada carpeta conserva una responsabilidad concreta y utiliza un `README.md` como índice con enlaces relativos.

Las instrucciones del agente permanecen en `.ai/`, la documentación pública en `docs/`, los materiales internos en `private/` y los
resultados verificables en `evidences/`. En este taller, `.ai/specific/04_documentation.md` define la ubicación canónica y enlaza el índice
principal `docs/README.md`.

### Cuándo usar

Es aplicable cuando un proyecto acumula documentación de gobierno, construcción y aprendizaje que debe poder localizarse sin conocer su
historial previo.

### Cómo usar

1. Definir una responsabilidad por carpeta y documento.
2. Numerar carpetas y archivos cuando el orden de lectura sea relevante.
3. Utilizar preferentemente NN_Nombre_Carpeta/ para directorios y NN_nombre-documento.md para archivos ordenados, respetando las
   convenciones particulares de cada proyecto.
4. Mantener un `README.md` breve en cada carpeta como índice de su contenido real.
5. Utilizar enlaces relativos y validarlos después de cada movimiento o renombrado.
6. Conservar en las instrucciones del proyecto el mapa canónico de responsabilidades documentales.

### Observaciones

La separación entre `.ai/`, `docs/`, `private/` y `evidences/` es una convención generalizable. Los nombres concretos de las carpetas
internas, el backlog, las decisiones OCR y los documentos de slices pertenecen a GymTimer Vision. `Reutilizable: Sí` identifica este
aprendizaje como candidato para otros proyectos, pero no lo convierte automáticamente en una regla global.

---

## 3. Próxima validación — Primer slice funcional

**Estado:** pendiente.

**Objetivo:** fotografía → OCR local en el navegador → texto reconocido.

El primer slice permitirá comprobar:

- Si las instrucciones para el AI coding agent son suficientes y no generan contradicciones.
- Si la estructura documental resulta práctica durante el desarrollo real.
- Si la estrategia de ramas y commits facilita la supervisión humana.
- Si las pruebas y evidencias permiten verificar resultados.
- Si el seguimiento de tareas garantiza continuidad entre sesiones.
- Si aparecen necesidades reales que justifiquen ampliar `.ai/`.

Tesseract.js se considera una tecnología candidata, pendiente de evaluación.

No se considera validada ninguna capacidad de OCR hasta disponer de pruebas y resultados reproducibles.

---

## 4. Principios consolidados

1. **Estabilidad antes que complejidad:** comenzar con lo mínimo que resuelva correctamente el problema.
2. **Supervisión humana:** el AI coding agent propone y ejecuta únicamente dentro de las autorizaciones recibidas.
3. **Una responsabilidad por documento:** evitar duplicidades y fuentes de información contradictorias.
4. **Evidencias antes que afirmaciones:** distinguir lo probado de lo planificado.
5. **KISS con criterio:** reutilizar herramientas útiles sin importar infraestructura innecesaria.
6. **Documentación reutilizable:** registrar conocimientos que sirvan para futuros proyectos.
7. **Desarrollo incremental:** validar un slice completo antes de ampliar el alcance.

---

## 5. Referencias

- [Presentación del proyecto](../../README.md)
- [Especificaciones del proyecto](../01_Gobernance/01_project-specifications.md)
- [Índice de evidencias](../../evidences/README.md)

Las referencias a los documentos de cada slice se incorporarán cuando existan.
