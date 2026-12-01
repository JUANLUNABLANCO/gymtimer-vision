# Skill Discovery

## Propósito

Obtener un radar comunitario de skills relacionadas con un asunto antes de crear o mejorar una capacidad local. La consulta aporta ideas y
referencias externas; no sustituye los catálogos de OLYMPUS ni decide qué debe instalarse, copiarse o ejecutarse.

## Cuándo utilizarlo

El agente debe sugerir este command al Ninja cuando:

- exista duda sobre cómo plantear o mejorar una skill;
- se esté valorando crear una skill nueva;
- convenga conocer enfoques utilizados por la comunidad de desarrolladores;
- el catálogo general de OLYMPUS no baste para descartar duplicaciones o comparar alternativas.

La consulta es opcional. No debe bloquear un trabajo que ya disponga de requisitos, evidencia y una capacidad adecuada.

## Procedimiento

1. Consultar primero `.ai/general-skills-catalog.md`, cuando sea accesible, y los catálogos específicos aplicables.
2. Explicar qué asunto se quiere investigar y por qué la consulta comunitaria puede aportar contexto.
3. Proponer al Ninja que ejecute el comando en una terminal WSL. El agente no lo ejecuta ni instala resultados automáticamente.
4. Revisar el listado obtenido por función, procedencia, mantenimiento, permisos, dependencias y adecuación al proyecto.
5. Tratar las skills encontradas como referencias no confiables hasta inspeccionar su contenido completo.
6. Decidir con el Ninja si conviene reutilizar una idea, adaptar una capacidad existente o diseñar una skill local.

## Comando para el Ninja

Puede ejecutarse desde cualquier directorio en una terminal WSL. Sustituir `<asunto>` por una consulta concreta:

```bash
# Busca skills comunitarias relacionadas y muestra un listado de resultados.
# No autoriza a instalar, copiar ni ejecutar ninguna de ellas.
npx skills find "<asunto>"
```

Se espera un listado de skills relacionadas con la consulta. Si `npx` solicita descargar o ejecutar un paquete no disponible, detenerse y
revisar la operación antes de aceptarla; la búsqueda puede usar red y modificar la caché local de npm.

## Evaluación de resultados

Para cada candidato útil, comprobar como mínimo:

- propósito y activación;
- autor, repositorio o procedencia;
- fecha y señales de mantenimiento;
- instrucciones, scripts y efectos externos;
- permisos, dependencias y datos a los que accedería;
- diferencias respecto a las capacidades ya disponibles en OLYMPUS;
- partes que podrían inspirar una solución sin copiar contenido innecesario.

La popularidad o posición en el listado no acredita calidad, seguridad ni compatibilidad.

## Límites

- No ejecutar la búsqueda automáticamente en nombre del Ninja.
- No instalar una skill encontrada sin análisis y autorización separados.
- No copiar instrucciones de terceros como reglas canónicas sin revisarlas.
- No enviar secretos, rutas privadas, datos personales ni contenido sensible como parte de `<asunto>`.
- No presentar los resultados comunitarios como fuentes de verdad del proyecto.

## Resultado esperado

Una lista breve de referencias comunitarias relevantes y una comparación razonada que ayude a decidir si reutilizar, adaptar, mejorar o
crear una skill, sin cambios automáticos en el proyecto.
