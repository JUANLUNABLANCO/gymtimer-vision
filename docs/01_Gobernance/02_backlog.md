# Backlog funcional

## Estado y alcance

Este backlog funcional fue aprobado expresamente por el Ninja el 2026-12-02. La aprobación comprende los tres slices, sus nombres, orden,
resultados, dependencias, aceptación resumida, riesgos y decisiones pendientes.

El backlog no autoriza por sí solo pasar a Story, crear ramas, instalar dependencias ni implementar código.

El orden aprobado prioriza la incertidumbre del OCR local antes de definir la interpretación y de integrar el recorrido completo.

La [especificación del proyecto](01_project-specifications.md) conserva los requisitos, las restricciones y los criterios generales.

## 1. `01-ocr-local`

- **Resultado:** el usuario puede seleccionar y previsualizar una fotografía en Chrome móvil, ejecutar el OCR localmente y visualizar el
  texto reconocido.
- **Valor:** comprueba pronto la viabilidad del OCR en el dispositivo de referencia y el procesamiento privado de la imagen.
- **Dependencia:** candidato OCR seleccionado y autorizado para evaluación.
- **Aceptación resumida:** la fotografía se selecciona y muestra; el OCR se ejecuta en el navegador; el texto reconocido queda visible; los
  errores básicos se muestran y existe evidencia observable de que la fotografía no se transmite fuera del dispositivo.
- **Riesgos:** precisión ante escritura real, tamaño de descarga, latencia, memoria disponible y compatibilidad móvil. Tesseract.js sigue
  siendo un candidato pendiente de validación.

### Viabilidad técnica pendiente de demostrar

El slice debe investigar los cinco aspectos siguientes mediante fotografías reales autorizadas y pruebas en el dispositivo de referencia:

| Aspecto        | Pregunta que debe resolver el primer slice                                                         |
| -------------- | -------------------------------------------------------------------------------------------------- |
| Precisión      | ¿Reconoce correctamente ejercicios, números, tiempos y otros elementos relevantes escritos a mano? |
| Rendimiento    | ¿Cuánto tarda en procesar una fotografía real?                                                     |
| Compatibilidad | ¿Funciona correctamente en Chrome móvil en el dispositivo de referencia?                           |
| Recursos       | ¿Cuánta memoria consume durante el procesamiento y qué limitaciones presenta?                      |
| Privacidad     | ¿Se procesa la fotografía sin transmitirla ni enviar su contenido a servidores externos?           |

Durante Story se definirán muestras, métodos de medición y criterios verificables, sin inventar umbrales o resultados. En particular:

- Contrastar el texto reconocido con resultados esperados definidos para las muestras autorizadas.
- Registrar tiempos observados, descargas y consumo de memoria; indicar las limitaciones cuando una medición no sea fiable.
- Comprobar el tráfico de red, distinguiendo la descarga de recursos técnicos del envío de fotografías o de su contenido.
- Conservar los resultados y las limitaciones como evidencias reproducibles en `evidences/`.
- Identificar las comprobaciones no ejecutadas o no verificables, sin presentarlas como superadas.

### Condición de continuidad

Si el primer slice demuestra que el reconocimiento local no es suficientemente fiable para las muestras autorizadas, ZEUS deberá presentar
los resultados, las limitaciones y las alternativas antes de continuar con el siguiente slice. No se cambiará de tecnología ni se ampliará
el alcance sin autorización expresa del Ninja.

La decisión de continuar, corregir, reconsiderar o detener el trabajo corresponde al Ninja, a partir de los resultados observados. Una
prueba satisfactoria con texto impreso o imágenes de ejemplo no demuestra por sí sola la viabilidad con escritura real del gimnasio.

## 2. `02-emom-interpreter`

- **Resultado:** el usuario puede introducir o editar un texto EMOM expresamente soportado y visualizar el JSON generado o los errores e
  incógnitas detectados.
- **Valor:** permite comprobar la interpretación determinista de forma observable e independiente del comportamiento probabilístico del OCR.
- **Dependencias:** aplicación mínima disponible, gramática EMOM aprobada y contrato JSON aprobado.
- **Aceptación resumida:** permite introducir o editar texto EMOM y visualizar el JSON resultante; los casos válidos producen el resultado
  esperado; los casos incompletos, ambiguos o incompatibles muestran errores o incógnitas; no se inventan datos y las pruebas utilizan texto
  controlado independiente de posibles errores del OCR.
- **Riesgos:** gramática demasiado amplia, ambigüedades no previstas, contrato JSON prematuro y acoplamiento accidental entre OCR e
  intérprete.

El resultado debe distinguir el texto reconocido por OCR, las correcciones manuales y los datos derivados de la interpretación. Ningún dato
inferido debe presentarse como reconocido directamente. El mecanismo concreto se definirá durante Story.

## 3. `03-photo-to-json`

- **Resultado:** el usuario puede recorrer en el dispositivo de referencia el flujo fotografía → OCR local → texto reconocido →
  interpretación EMOM → JSON.
- **Valor:** entrega y verifica el resultado funcional completo del taller para un formato EMOM expresamente soportado.
- **Dependencias:** aceptación de `01-ocr-local` y `02-emom-interpreter`, además de fotografías autorizadas con resultados esperados
  definidos.
- **Aceptación resumida:** una fotografía EMOM autorizada produce un JSON semánticamente contrastado; los errores o incógnitas son visibles;
  los fallos pueden atribuirse al OCR, al intérprete o a la integración; se aportan evidencias de privacidad y mediciones de descarga,
  respuesta y memoria en el dispositivo de referencia.
- **Riesgos:** errores encadenados, diferencias entre escritorio y móvil, muestras insuficientes y rendimiento del recorrido completo.

La integración debe preservar la distinción entre reconocimiento OCR, corrección manual e interpretación derivada.

## Decisiones pendientes por slice

- `01-ocr-local`: seleccionar el candidato OCR que se evaluará; el slice decidirá adoptarlo o descartarlo según las pruebas y los resultados
  observados. Tesseract.js continúa siendo un candidato, no una dependencia adoptada. También siguen pendientes la herramienta de build, el
  framework de pruebas, las muestras autorizadas, la forma de servir la aplicación al teléfono y los métodos de comprobación de precisión,
  rendimiento, compatibilidad, memoria y privacidad.
- `02-emom-interpreter`: gramática del primer EMOM, contrato JSON, validación y representación de la procedencia de datos.
- `03-photo-to-json`: conjunto final de pruebas integradas y evidencias publicables.

Solo se concretará el siguiente slice después de aprobar el backlog y recibir autorización separada para pasar a Story. Si se autoriza su
desarrollo, cada slice utilizará su rama `feature/NN-nombre-del-slice` desde el `main` actualizado.

## Trazabilidad documental

Los documentos detallados de los slices aprobados se ubicarán en `docs/02_Development/02_Slices/`, conforme a la
[organización documental](../../.ai/specific/04_documentation.md).
Cuando exista el documento de un slice, enlazarlo desde su apartado de este backlog mediante una ruta relativa. No crear documentos de
slices futuros anticipadamente.

El backlog conserva la planificación resumida; la ejecución y las decisiones técnicas se documentan en el slice correspondiente, y las
pruebas y resultados verificables en `evidences/`. El estado operativo permanece en `.ai/specific/03_tasks.md`, sin duplicar contenidos.
