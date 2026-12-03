# Project specifications

## Estado del documento

Este documento reúne los objetivos, requisitos, restricciones y criterios aprobados para GymTimer Vision. El desarrollo funcional todavía
no ha comenzado.

La ampliación del alcance, la adopción de una dependencia o el paso entre slices requiere aprobación del human supervisor. Las decisiones
pendientes no deben presentarse como implementadas.

## Propósito

GymTimer Vision es un taller de aprendizaje y experimentación con inteligencia artificial aplicada al desarrollo web. Su objetivo es
construir una aplicación sencilla que permita seleccionar desde un teléfono una fotografía de una pizarra de gimnasio, reconocer localmente
su texto, interpretar configuraciones temporales expresamente soportadas y mostrar un JSON estructurado.

El taller debe enseñar cómo integrar una capacidad probabilística en una aplicación convencional y cómo separarla de la lógica
determinista. No pretende convertirse en un producto comercial ni ejecutar un cronómetro.

## Recorrido funcional aprobado

La aplicación deberá permitir:

1. Abrir la web desde Chrome en el teléfono de referencia.
2. Seleccionar una fotografía de la galería y mostrarla.
3. Ejecutar el OCR dentro del navegador sin enviar la imagen a un servidor o servicio externo.
4. Mostrar el texto reconocido.
5. Interpretar al menos un formato sencillo y expresamente soportado.
6. Generar y validar un JSON estructurado.
7. Mostrar datos desconocidos, ambigüedades y errores sin inventar información.

El primer caso de referencia será un entrenamiento EMOM sencillo. La gramática exacta todavía debe definirse y aprobarse.

## Arquitectura y restricciones aprobadas

- Frontend web con HTML, CSS y TypeScript.
- Procesamiento de imagen y OCR dentro del navegador.
- Tesseract.js como candidato inicial pendiente de validación.
- Intérprete temporal basado inicialmente en reglas TypeScript comprensibles y comprobables.
- JSON como contrato estructurado, sencillo y extensible.
- Alojamiento estático o servidor mínimo para entregar la aplicación y sus recursos.
- Sin inferencia en el servidor ni persistencia de fotografías.
- Sin API externa de inteligencia artificial.
- Sin base de datos salvo necesidad técnica posterior aprobada expresamente.
- Sin GPU de servidor, infraestructura SaaS ni sustitución automática por una solución cloud.

La herramienta de build, el framework de pruebas y la forma concreta de servir la aplicación al teléfono siguen pendientes de evaluación.

## Separación de responsabilidades técnicas

El diseño deberá conservar tres fronteras comprobables:

```text
fotografía → OCR local → texto reconocido → reglas TypeScript → JSON validado
```

- **OCR:** capacidad probabilística que puede devolver resultados correctos, parciales o incorrectos.
- **Intérprete:** reglas deterministas aplicadas a texto controlado y comprobable.
- **Integración:** recorrido completo que conecta fotografía, OCR, interpretación y JSON.

Los errores deben poder atribuirse al OCR, al intérprete o a la integración siempre que la evidencia lo permita.

## Principios del contrato JSON

El contrato deberá diferenciar:

- Datos reconocidos directamente.
- Datos derivados mediante una regla conocida.
- Datos desconocidos.
- Datos ambiguos.
- Advertencias y errores.

No debe inventar ejercicios, descansos, repeticiones ni duraciones ausentes. Un JSON sintácticamente válido no demuestra por sí solo que la
interpretación sea correcta.

El esquema concreto, los nombres de los campos y su mecanismo de validación permanecen pendientes.

## Privacidad

- Las fotografías deberán procesarse dentro del navegador.
- No se enviarán a un backend ni a un servicio externo.
- No se conservará un historial de fotografías.
- Las pruebas deberán aportar evidencia observable del comportamiento de red; el diseño previsto no basta como demostración.
- Las fotografías reales, capturas sensibles y documentos internos permanecerán fuera del repositorio público salvo autorización expresa.
- El material publicable deberá estar autorizado o anonimizado.

## Estrategia de pruebas

### OCR

- Utilizar fotografías reales autorizadas.
- Comparar manualmente imagen, texto esperado y texto obtenido.
- Registrar resultados correctos, incorrectos y parciales.

### Intérprete

- Utilizar entradas de texto controladas.
- Definir resultados JSON esperados.
- Incluir casos válidos, incompletos, ambiguos e incompatibles con los formatos soportados.

### Integración

- Recorrer el flujo completo desde la fotografía hasta el JSON.
- Contrastar manualmente el significado del resultado.
- Identificar qué componente produjo cada fallo observado.

### Dispositivo y privacidad

- Comprobar la aplicación en Chrome en el teléfono de referencia.
- Verificar selección y visualización de una fotografía real.
- Aportar evidencia de que la fotografía no sale del dispositivo.
- Registrar descarga inicial, tiempo de respuesta y consumo de memoria que pueda observarse razonablemente.

El dispositivo declarado es `Poco 14 Max Pro`. Las versiones reales del dispositivo, sistema operativo y navegador deberán registrarse al
comenzar las pruebas móviles.

## Development workflow

El trabajo seguirá el flujo:

```text
Idea → Backlog → Story → Pair → Verificación → Registro
```

- El backlog contendrá pocos slices verticales con valor observable.
- El backlog aprobado se registrará en `main` antes de crear la rama del primer slice; no se utilizará una rama exclusiva para el backlog.
- Solo se refinará el siguiente slice.
- Cada slice tendrá objetivo, exclusiones, criterios de aceptación, archivos afectados, pruebas y evidencias.
- Cada slice funcional utilizará una rama `feature/NN-nombre-del-slice` creada desde el `main` actualizado.
- El AI coding agent implementará y explicará en pasos pequeños.
- El human supervisor ejecutará los comandos de terminal y controlará commits, push e integración.
- Ningún slice se cerrará ni se iniciará el siguiente sin aceptación expresa.
- TDD se utilizará cuando aporte valor, no como una ceremonia obligatoria.

La secuencia operativa completa se define en la
[estrategia Git del workflow](../../.ai/specific/05_project-workflows.md#5-estrategia-git-para-backlog-y-slices).

## Criterios mínimos de aceptación

Antes de declarar éxito funcional deberá existir evidencia suficiente de:

- Carga de la aplicación en Chrome en el dispositivo de referencia.
- Selección y visualización de una fotografía real.
- Ejecución local del OCR y visualización de su texto.
- Pruebas independientes del OCR y del intérprete.
- Interpretación de al menos un formato sencillo soportado.
- Generación de JSON válido y contraste manual de su significado.
- Identificación de datos desconocidos y tratamiento de imágenes ilegibles.
- Ausencia de envío de la fotografía fuera del dispositivo.
- Mediciones observadas de descarga, latencia y memoria.

## Resultados de cierre posibles

### Éxito funcional

Solo podrá declararse si la aplicación satisface los criterios funcionales y de aceptación con evidencia suficiente en el dispositivo de
referencia.

### Investigación concluida con limitaciones

Si el OCR local resulta insuficiente ante las pizarras manuscritas, el taller podrá cerrarse como investigación con limitaciones. Deberá
documentar ejemplos, fallos, separación de responsabilidades, causas observables, alternativas locales y una recomendación fundamentada.

Este resultado no permite declarar cumplidos los requisitos funcionales que hayan fallado ni autoriza automáticamente a implementar otra
alternativa.

## Alcance excluido

No se implementarán:

- Cronómetro funcional.
- Usuarios, autenticación o pagos.
- Base de datos de entrenamientos o historial de fotografías.
- Aplicación móvil nativa.
- Sistema multiagente, RAG o base vectorial.
- Entrenamiento o ajuste fino de modelos.
- Infraestructura de GPU.
- Backend, Docker o despliegue complejo sin necesidad imprescindible y aprobación previa.
- Funciones, bibliotecas o servicios no necesarios para el taller.

## Entregables previstos

- Código y documentación del taller.
- Relación de slices, ramas, estados y aceptaciones.
- Contrato JSON y ejemplos representativos.
- Pruebas automatizadas o reproducibles y sus resultados.
- Muestras autorizadas con resultados esperados y obtenidos.
- Evidencia de privacidad y funcionamiento en el dispositivo de referencia.
- Mediciones observadas de descarga, latencia y memoria.
- Incidencias, limitaciones, decisiones y alternativas evaluadas.
- Informe final que distinga lo implementado, aceptado, fallido y pendiente.

## Decisiones pendientes

- Gramática exacta del primer EMOM soportado.
- Adopción o descarte de Tesseract.js tras su validación.
- Herramienta de build y framework de pruebas mínimos.
- Contrato JSON concreto y mecanismo de validación.
- Forma de servir la aplicación al teléfono.
- Fotografías autorizadas y política de conservación de cada muestra.
- Versiones reales del teléfono, sistema operativo y Chrome.

Ninguna de estas decisiones pendientes autoriza por sí sola a crear dependencias, código o infraestructura.

## Referencias públicas

- [Visión general del proyecto](../../README.md)
- [Backlog funcional](02_backlog.md)
- [Registro y conservación de evidencias](../../evidences/README.md)
