# Instrucciones para agentes

## Propósito

Punto de entrada para agentes que trabajan en este taller.

1. Leer `.ai/generic/00_readme.md` y aplicar solo las reglas pertinentes.
2. Leer `.ai/specific/00_readme.md` y cargar solo el contexto de la tarea.
3. Consultar el workflow del taller y la skill `to-vertical-slices` antes de planificar, implementar o cerrar un slice.
4. Consultar `.ai/specific/04_documentation.md` antes de crear o actualizar planificación, desarrollo o evidencias.
5. Leer `.ai/generic/02_memory.md` si hay que retomar trabajo de otra sesión.
6. No buscar ni copiar automáticamente instrucciones privadas de otros proyectos.

## Autoridad y alcance

- El human supervisor decide objetivos, alcance, aceptación, commits y publicación.
- El AI coding agent propone, explica, implementa lo autorizado y presenta evidencias.
- No ejecutar cambios ajenos al encargo ni añadir herramientas por rutina.
- Ante una decisión no cubierta, detenerse y consultar.
- Mantener una fuente canónica por dato: instrucciones en `.ai/`; resultados y aprendizaje en `docs/`.
- No publicar datos privados, rutas personales, credenciales ni documentos internos de sistemas externos.

## Markdown y cierre

- Para cualquier `.md`, leer `.ai/generic/04_markdown.md` y usar el validador documentado.
- Al mover o renombrar archivos, localizar y corregir los enlaces relativos afectados.
- Validar los Markdown modificados antes de finalizar.
- Indicar qué se cambió, qué se probó, qué no se verificó y qué queda pendiente.
- No declarar completada una tarea con errores conocidos.
- Aplicar el contrato de salida vigente.

Si se crearon o modificaron archivos, la respuesta final debe terminar con un único bloque de código con un comando por archivo:

separado por tipos de archivos, ejemplo: (son ejemplos inventados, pueden no coincidir con rutas y archivos verdaderos, no tener en cuenta.)

```bash
# Control
code ".ai/specific/02_architecture.md"
code ".ai/specific/03_tasks.md"
code ".ai/specific/05_project-workflows.md"
code ".ai/specific/memory/20261203_daily.md"
code ".ai/specific/generated/projects-overview.md"
code ".ai/specific/state/projects-registry.json"
code ".ai/general-skills-catalog.md"

# Docs
code "README.md"
code "docs/README.md"
code "docs/structure.md"
code "docs/01_Gobernance/README.md"

# Others
code "ruta/relativa/archivo.ext"
```

Usar rutas relativas a la raíz del proyecto, incluir solo los archivos creados o modificados y no añadir texto después del bloque.
