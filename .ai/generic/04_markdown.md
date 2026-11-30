# Convenciones de Markdown

## Estructura

- Usar un solo H1 por archivo.
- No saltar niveles de encabezado.
- No terminar encabezados con puntuación.
- Dejar líneas en blanco alrededor de listas y bloques.
- Usar `-` para listas no ordenadas.
- Indicar el lenguaje en los bloques de código.
- Usar `text` cuando el bloque contenga texto plano.
- Mantener los documentos fáciles de revisar.

## Listas numeradas

Antes de listas numeradas largas o que puedan activar `MD029`, añadir:

```html
<!-- markdownlint-disable MD029 -->
```

Si después de la lista continúa contenido donde convenga reactivar la regla, añadir:

```html
<!-- markdownlint-enable MD029 -->
```

## Enlaces

- Preferir enlaces relativos.
- Comprobar los enlaces cuando se muevan o renombren archivos.
- No añadir enlaces que no ayuden a navegar.

## Nombres

Cuando el orden sea importante, usar numeración:

```text
00_readme.md
01_context.md
02_architecture.md
```

Para nombres nuevos, preferir minúsculas y guiones:

```text
documento-principal.md
flujo-de-trabajo.md
```

Respetar las convenciones existentes cuando cambiarlas pueda romper referencias.

## Lenguaje

- Escribir el español con ortografía y puntuación correctas.
- Usar tildes, eñes y signos de apertura.
- No convertir texto español a ASCII salvo necesidad técnica.
- Respetar la configuración de Markdownlint del proyecto.

## Reglas para líneas y tablas

- Mantén todas las líneas físicas de Markdown en un máximo de 140 caracteres.
- Mantén las tablas en Markdown GFM mientras sus filas no superen los 140 caracteres.
- Si una tabla no puede mantenerse dentro de 140 caracteres sin perder información, conviértela a HTML.
- Distribuye el HTML en varias líneas para que ninguna línea supere los 140 caracteres.
- No desactives MD013 para acomodar tablas anchas.
- No trunques ni elimines contenido para cumplir el límite de longitud.
