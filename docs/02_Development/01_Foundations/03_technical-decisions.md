# Decisiones técnicas

## Estado

La Story de `01-ocr-local` está aprobada. Pair, instalación, implementación, pruebas funcionales y evidencias continúan pendientes de
autorización separada. Las tecnologías aprobadas todavía no están instaladas.

## Base técnica del primer slice

Se ha decidido preparar una aplicación mínima con HTML, CSS y TypeScript estricto, servida y construida con Vite. Vitest comprobará la
lógica determinista mediante dobles del adaptador OCR. El motor real deberá verificarse por separado en Chrome móvil.

Esta separación evita confundir el correcto funcionamiento de la interfaz con la precisión, privacidad o estabilidad del OCR.

## Tesseract.js como candidato de evaluación

Tesseract.js `7.0.0` está autorizado para evaluación, pero no adoptado definitivamente. Se evaluará con un único worker, el motor
LSTM-only, una fotografía cada vez y recursos OCR servidos desde el mismo origen para observar el comportamiento real sin recurrir a un
servicio externo.

La evaluación permite comprobar pronto la principal incertidumbre del proyecto sin convertir una propuesta tecnológica en una dependencia
definitiva.

## Requisitos mínimos para su adopción

La recomendación de adopción deberá apoyarse en resultados reproducibles que permitan comprobar:

1. Precisión suficiente con fotografías reales autorizadas y sus transcripciones esperadas.
2. Rendimiento aceptable en el móvil de referencia, registrando inicialización y tiempo de OCR.
3. Compatibilidad con la versión real de Chrome móvil utilizada en la prueba.
4. Consumo de memoria que permita un funcionamiento estable, o la limitación de medición si no puede observarse con fiabilidad.
5. Procesamiento local sin transmitir las fotografías ni su contenido al exterior.

No existen umbrales numéricos aprobados para precisión, rendimiento o memoria. Los resultados se presentarán al Ninja con sus condiciones y
limitaciones para que decida si son suficientes.

## Resultado insuficiente y autoridad

Si el candidato no cumple los requisitos, ZEUS documentará las evidencias, las limitaciones y las alternativas antes de proponer cualquier
continuación. No se sustituirá el motor ni se ampliará el alcance automáticamente.

Solo el Ninja puede autorizar la adopción, el descarte o la sustitución del motor OCR.

## Referencias

- [Technology stack](./02_technology-stack.md)
- [Slice 01 — OCR local](../02_Slices/01-ocr-local.md)
