---
name: capture-project-knowledge
description: >
  Capturar, documentar e indexar aprendizajes, decisiones y procedimientos
  comprobados durante un proyecto, distinguiendo conocimiento local de
  conocimiento potencialmente reutilizable. Usar cuando el responsable pida
  registrar lo aprendido o preparar conocimiento para otros proyectos.
---

# Capture Project Knowledge

## Objetivo

Conservar conocimiento útil obtenido durante el trabajo real sin duplicar
información ni convertir automáticamente experiencias locales en reglas globales.

## Activación

Usar esta skill cuando el responsable solicite documentar un aprendizaje,
una decisión técnica o un procedimiento aprendido en el proyecto.

La invocación no autoriza ejecutar instalaciones, aplicar procedimientos,
modificar código ni propagar reglas a otros proyectos.

## Procedimiento

1. Leer `AGENTS.md` y únicamente las instrucciones aplicables de `.ai/`.
2. Descubrir las rutas de documentación del proyecto mediante sus instrucciones
   vigentes, como `.ai/specific/04_documentation.md` cuando exista.
3. Localizar el registro de aprendizajes y el índice de su directorio. No asumir
   las rutas ni la numeración de un proyecto concreto.
4. Revisar solo las fuentes necesarias: documentos, archivos, decisiones, Git
   y evidencias disponibles. Separar hechos comprobados de propuestas.
5. Buscar si el aprendizaje ya existe. Ampliar la entrada pertinente si aporta
   información nueva; no crear duplicados.
6. Determinar si es reutilizable:
   - **Sí:** puede ser útil en otros proyectos bajo condiciones identificables.
   - **No:** depende del contexto particular o aún no hay base para generalizar.
   Si existe duda, usar **No** e indicar la incertidumbre en Observaciones.
7. Añadir o actualizar una entrada breve en el registro existente siguiendo
   la plantilla de abajo. No sustituir el resto del documento.
8. Añadir o actualizar en el `README.md` del directorio una referencia relativa
   al encabezado del aprendizaje con una explicación de una línea. Evitar
   entradas duplicadas o enlaces rotos.
9. Validar enlaces y Markdown con el procedimiento disponible en el proyecto.
10. Informar de los archivos afectados, lo registrado, la validación realizada
    y lo que queda pendiente de comprobar o aprobar.

Si no existe un registro o un índice, no inventar una jerarquía nueva: consultar
las reglas documentales del proyecto y proponer la ubicación mínima necesaria.

## Plantilla de entrada

```markdown
## Nombre del aprendizaje

**Reutilizable:** Sí/No

### Contexto

Situación que originó el aprendizaje.

### Aprendizaje

Conocimiento, decisión o solución obtenida.

### Cuándo usar

Circunstancias en las que resulta aplicable.

### Cómo usar

Pasos mínimos para reproducirlo o aplicarlo.

### Observaciones

Limitaciones, precauciones, estado de validación y referencias, si corresponden.
```

Mantener los apartados concisos. No inventar pasos, resultados, versiones,
comandos ni pruebas. Cuando algo no haya sido ejecutado, etiquetarlo como
propuesta o pendiente de validación, no como procedimiento demostrado.

Si la conclusión es una elección tecnológica, documentar **cuándo conviene**
y **cuándo no**, sin declarar obligatoria la tecnología para otros proyectos.

## Índice

En el `README.md` del directorio de aprendizajes, añadir una referencia breve,
por ejemplo:

```markdown
- [Organización documental de proyectos](01_lessons-learned.md#organización-documental-de-proyectos):
  separación de instrucciones, desarrollo y evidencias para facilitar la revisión.
```

Adaptar nombres, rutas y fragmentos al proyecto real. Comprobar que el enlace
resuelve y seguir el estilo ya existente del índice.

## Límites y autoridad

- El registro local conserva la fuente de verdad del aprendizaje.
- **Reutilizable: Sí** significa *candidato a reutilización*, no aprobación
  automática como regla, skill o estándar global.
- La promoción a `.ai/generic/` u otros proyectos exige una decisión y un
  proceso de distribución independientes, bajo la autoridad del Ninja.
- No copiar material privado, secretos, fotografías o instrucciones internas
  a documentación pública sin autorización.
- Respetar la estructura, nomenclatura, convenciones Markdown y permisos del
  proyecto donde se ejecute.
- No crear carpetas, archivos auxiliares, commits ni publicaciones innecesarios.
- Si faltan pruebas, registrar la limitación; no presentar inferencias como
  hechos verificados.

## Resultado esperado

Un aprendizaje incorporado o actualizado en el registro documental vigente,
con entrada navegable en su índice, sin duplicados y con su reutilización
claramente identificada.
