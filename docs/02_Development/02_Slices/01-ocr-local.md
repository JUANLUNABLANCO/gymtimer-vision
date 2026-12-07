# Slice 01 — OCR local

## Estado

- **Fase:** Story aprobada por el Ninja el 2026-12-03.
- **Rama:** `feature/01-ocr-local`.
- **Implementación:** no iniciada.
- **Dependencias funcionales:** instaladas y comprobadas durante la Fase I; configuración reproducible registrada.
- **Pruebas y evidencias:** no ejecutadas ni generadas.
- **Pair:** pendiente de autorización expresa para la Fase II.

La aprobación original de esta Story no autorizó Pair ni implementación. La Fase I autorizó posteriormente la instalación y su cierre Git,
pero no la Fase II, las pruebas funcionales ni las evidencias. Tesseract.js continúa siendo un candidato de evaluación.

### Preparación técnica de la Fase I — 2026-12-07

- El cierre documental se publicó en `main` mediante el commit `97fa0f5`.
- `feature/01-ocr-local` se actualizó por fast-forward y quedó sincronizada con su rama remota en ese commit.
- Se crearon `package.json` y `package-lock.json`; ambos registran las seis versiones directas fijadas exactamente.
- Se instalaron las seis versiones exactas aprobadas con Node.js `24.18.1` y npm `11.16.0` en WSL.
- `npm ls --depth=0` confirmó un árbol coherente y las instalaciones informaron cero vulnerabilidades.
- Se comprobaron el worker, el modelo inglés y las variantes LSTM normal, SIMD y Relaxed SIMD. La incidencia de localización quedó resuelta
  en las [decisiones técnicas](../01_Foundations/03_technical-decisions.md#distribución-observada-de-tesseractjs-core-7).
- El [technology stack](../01_Foundations/02_technology-stack.md#entorno-reproducible) registra la recuperación mediante `npm ci`.
- npm mantuvo bloqueado el script opcional de instalación de Tesseract.js; no se autorizó ni fue necesario para preparar los recursos.

No se crearon scripts, interfaz, módulos OCR ni pruebas, y no se ejecutaron build, servidor, OCR ni verificaciones móviles.

## Objetivo y valor

Permitir que el usuario seleccione y previsualice una fotografía desde Chrome móvil, ejecute OCR dentro del navegador y visualice el texto
reconocido.

El slice debe comprobar pronto la principal incertidumbre del taller: si un candidato OCR local puede ejecutarse con fotografías reales de
pizarras en el dispositivo de referencia, manteniendo la imagen dentro del navegador y mostrando los fallos sin inventar información.

## Historia de usuario

Como usuario que consulta una pizarra de gimnasio, quiero seleccionar una fotografía y ver el texto reconocido localmente para comprobar si
el OCR resulta útil antes de interpretar el entrenamiento.

## Resultado observable

El usuario puede recorrer este flujo:

```text
abrir la web → seleccionar fotografía → previsualizarla → ejecutar OCR local → ver texto o error
```

La salida de este slice es texto OCR sin interpretación EMOM ni generación de JSON.

## Alcance incluido

- Aplicación web mínima con HTML, CSS y TypeScript.
- Carga en Chrome del dispositivo de referencia.
- Selección desde la galería de, como mínimo, imágenes JPEG y PNG.
- Previsualización local de una única fotografía.
- Inicio explícito del reconocimiento por el usuario.
- OCR ejecutado en un Web Worker o mecanismo equivalente dentro del navegador.
- Visualización del texto bruto devuelto por el motor OCR.
- Medición basal con idioma `eng`, sin diccionarios personalizados, listas blancas ni normalizaciones.
- Estados visibles de espera, procesamiento, finalización y error.
- Tratamiento básico de ausencia de imagen, formato no soportado, resultado vacío y fallo del motor.
- Pruebas aisladas de la lógica controlable sin depender de la precisión real del OCR.
- Verificación manual en móvil, privacidad observable y mediciones reproducibles.
- Propuesta documentada de adoptar o descartar el candidato OCR según los resultados observados, pendiente de decisión del Ninja.

## Alcance excluido

- Interpretación de EMOM u otros formatos de entrenamiento.
- Contrato, validación o visualización de JSON funcional.
- Cronómetro, historial, persistencia, autenticación o backend.
- Captura directa con la cámara como requisito diferenciado de la selección desde galería.
- Procesamiento por lotes o selección de varias fotografías.
- Preprocesamiento avanzado, corrección manual o edición de la imagen.
- Entrenamiento, ajuste fino o modificación del motor OCR.
- API externa de OCR o inteligencia artificial.
- Umbral contractual de precisión que no haya sido aprobado previamente.
- Implementación automática de otro motor si el candidato evaluado se descarta.
- Modelo de idioma `spa`, diccionarios personalizados, listas blancas y normalizaciones del texto OCR.

## Dependencias y decisiones

### Condiciones ya aprobadas

- El procesamiento OCR se realiza dentro del navegador.
- La fotografía no se envía a un backend ni a un servicio externo.
- La interfaz utiliza HTML, CSS y TypeScript.
- El teléfono de referencia declarado es `Poco 14 Max Pro` y el navegador es Chrome.
- Las fotografías reales permanecen privadas salvo autorización expresa para publicarlas.

### Decisiones técnicas aprobadas el 2026-12-03

- **Candidato OCR:** evaluar Tesseract.js mediante un único worker y una fotografía cada vez. Utilizar explícitamente `OEM.LSTM_ONLY`,
  `legacyCore: false` y `legacyLang: false`. Al cerrar el slice, presentar los resultados y una recomendación para que el Ninja decida si
  lo adopta, descarta o sustituye.
- **Build y desarrollo:** utilizar Vite con configuración equivalente a `vanilla-ts`, sin framework de interfaz.
- **TypeScript:** activar comprobación estricta y ejecutar el type-check mediante un comando separado del servidor y del build de Vite.
- **Pruebas:** utilizar Vitest para la lógica TypeScript y dobles del adaptador OCR. Las pruebas simuladas no sustituyen la comprobación del
  motor real.
- **Recursos OCR:** servir worker, núcleo WebAssembly y un único modelo de idioma desde el mismo origen, sin CDN durante el flujo evaluado.
- **Idioma inicial:** utilizar `eng` con `@tesseract.js-data/eng@1.0.0` y el recurso
  `4.0.0_best_int/eng.traineddata.gz`. `spa` queda fuera del primer slice.
- **Acceso móvil:** elegir un mecanismo mínimo y seguro para servir la aplicación al teléfono desde el entorno WSL.

Tesseract.js ofrece una API de navegador basada en workers y WebAssembly. Su configuración por defecto puede descargar componentes y datos
de idioma desde ubicaciones externas; por eso las rutas de esos recursos forman parte de la decisión de privacidad del slice.

### Criterios mínimos para decidir la adopción

La evaluación debe aportar resultados reproducibles sobre:

1. Precisión suficiente con fotografías reales autorizadas y sus transcripciones esperadas.
2. Rendimiento aceptable en el móvil de referencia, separando inicialización y tiempo de OCR.
3. Compatibilidad con la versión real de Chrome móvil utilizada.
4. Consumo de memoria que permita un funcionamiento estable, o una limitación documentada si no puede medirse con fiabilidad.
5. Procesamiento local sin transmitir las fotografías ni su contenido al exterior.

No se han aprobado umbrales numéricos para precisión, rendimiento o memoria. Si los resultados son insuficientes, se presentarán las
evidencias, las limitaciones y las alternativas antes de continuar. Solo el Ninja puede autorizar la adopción, el descarte o la sustitución
del motor OCR.

### Información de entrada para Pair

- Consultar los datos ya aportados sobre teléfono, sistema operativo y Chrome sin trasladar material privado al repositorio.
- Utilizar únicamente las fotografías y transcripciones autorizadas, respetando su política de conservación.
- Confirmar durante la Fase II el mecanismo de acceso del teléfono al servidor de desarrollo.
- Utilizar las versiones exactas ya instaladas y registradas en el lockfile.
- Obtener autorización expresa para iniciar la Fase II de Pair, implementación y pruebas unitarias.

### Versiones instaladas y compatibilidad

Versiones consultadas el 2026-12-03 e instaladas y comprobadas durante la Fase I el 2026-12-07:

- **Node.js `24.18.1`:** versión ya instalada mediante NVM. Cumple los requisitos de Vite y Vitest propuestos.
- **npm `11.16.0`:** versión asociada al Node.js instalado. No se propone actualizarla para este slice.
- **Vite `8.4.1`:** versión estable publicada; admite Node.js `^20.19.0 || >=22.12.0`.
- **TypeScript `7.0.2`:** versión estable publicada; se utilizará con opciones estrictas y `tsc --noEmit`.
- **Vitest `5.1.2`:** versión estable publicada; admite Node.js `^22.12.0 || ^24.0.0 || >=26.0.0` y Vite `^8.0.0`.
- **Tesseract.js `7.0.0`:** versión estable publicada y candidato de evaluación.
- **Tesseract.js Core `7.0.0`:** misma versión mayor que Tesseract.js. Se fija directamente para copiar recursos de forma reproducible.
- **Datos de idioma `1.0.0`:** `@tesseract.js-data/eng@1.0.0` con el modelo `4.0.0_best_int/eng.traineddata.gz`.

El tag `latest` de `tesseract.js-core` apunta actualmente a `6.1.2`, aunque `7.0.0` está publicado. La instalación propuesta fija
explícitamente `7.0.0` para evitar resolver una versión principal incompatible con Tesseract.js `7.0.0`.

Vite transpila TypeScript, pero no realiza comprobación de tipos. Por eso el script `typecheck` ejecutará `tsc --noEmit` y el build deberá
depender de ese resultado.

## Criterios de aceptación

- **CA-01 — Entorno registrado:** se documentan el modelo y las versiones reales del dispositivo, sistema operativo y Chrome utilizados.
- **CA-02 — Carga móvil:** la aplicación carga en Chrome del dispositivo de referencia mediante el procedimiento acordado.
- **CA-03 — Selección:** el usuario puede seleccionar desde la galería una imagen JPEG o PNG autorizada.
- **CA-04 — Previsualización:** la imagen seleccionada se muestra sin enviarse previamente a ningún servidor.
- **CA-05 — Control:** el OCR solo comienza mediante una acción explícita y muestra un estado de procesamiento.
- **CA-06 — Ejecución local:** el motor OCR procesa la fotografía dentro del navegador sin enviar sus bytes fuera del dispositivo.
- **CA-07 — Texto visible:** el texto bruto obtenido queda visible, se conserva sin normalizaciones y permite distinguir un resultado con
  contenido de uno vacío.
- **CA-08 — Errores visibles:** la ausencia de imagen, un formato no soportado, un resultado vacío y un fallo controlado muestran mensajes
  comprensibles sin inventar texto.
- **CA-09 — Casos reales:** se registran resultados correctos, parciales o incorrectos observados con las muestras autorizadas; no se exige
  un umbral numérico de precisión no aprobado.
- **CA-10 — Privacidad:** una inspección reproducible de red distingue las descargas de recursos de la aplicación de cualquier transmisión
  de la fotografía y confirma que, durante los flujos probados, no se enviaron sus bytes fuera del dispositivo. La evidencia registra el
  dispositivo, navegador, muestra, procedimiento y solicitudes observadas.
- **CA-11 — Rendimiento observado:** se registran tamaño de descarga, tiempo de inicialización y tiempo de OCR. La memoria se registra si el
  entorno ofrece una medición fiable; en caso contrario se documenta la limitación.
- **CA-12 — Verificación técnica:** las pruebas automáticas aprobadas, la comprobación de tipos y el build terminan correctamente.
- **CA-13 — Decisión del candidato:** ZEUS presenta los resultados, las limitaciones y su recomendación sobre adoptar o descartar
  el candidato OCR; el Ninja aprueba expresamente la decisión final antes de continuar con el siguiente slice.

## Estrategia de pruebas

### Pruebas automáticas propuestas

- Validación de ausencia de archivo y de tipos admitidos.
- Generación y liberación controlada de la previsualización local.
- Flujo exitoso del adaptador OCR mediante un doble determinista.
- Resultado vacío y error del adaptador mediante dobles controlados.
- Representación de estados de espera, procesamiento, resultado y error.
- Comprobación de tipos TypeScript y build de producción.

Las pruebas con dobles comprueban la aplicación, no la precisión ni la privacidad del motor OCR real.

### Verificaciones manuales propuestas

- Carga en Chrome móvil y selección desde la galería.
- Previsualización de cada muestra autorizada.
- OCR real con comparación entre fotografía, texto esperado y texto obtenido.
- Caso sin imagen, formato no soportado, resultado vacío y fallo controlado.
- Inspección del tráfico durante selección, previsualización y reconocimiento.
- Medición de descarga inicial, inicialización, OCR y memoria cuando sea observable.
- Repetición del flujo para detectar acumulación visible de recursos o degradación.

## Evidencias previstas

Las evidencias se crearán solo después de ejecutar las verificaciones y deberán seguir la guía de `evidences/`.

- Registro de entorno y procedimiento de acceso móvil.
- Comparación por muestra: referencia privada, texto esperado, texto obtenido y estado.
- Registro de tráfico que permita comprobar la ausencia de envío de la fotografía.
- Mediciones observadas con sus condiciones y limitaciones.
- Resultado de pruebas automáticas, comprobación de tipos y build.
- Decisión final sobre el candidato OCR.

Las fotografías privadas no se copiarán a `evidences/` ni al repositorio público. La evidencia utilizará una referencia local o una muestra
anonimizada y autorizada.

## Implementación propuesta

### Enfoque mínimo

- Mantener una interfaz sin framework.
- Separar selección y previsualización, contrato del adaptador OCR e integración concreta del candidato.
- Utilizar un único worker para una fotografía cada vez.
- Mostrar el texto bruto sin transformarlo ni interpretarlo.
- Conservar el texto OCR bruto para que una interpretación posterior pueda normalizar términos conocidos sin ocultar el reconocimiento
  original.
- Liberar recursos de previsualización y terminar el worker cuando corresponda.
- Mantener la red limitada a la entrega de recursos aprobados; no implementar subida de archivos.

### Archivos previstos

La lista concreta se confirmará antes de Pair. Como referencia mínima:

- `package.json` y lockfile: scripts y dependencias aprobadas, incluidos `predev`, `prebuild` y `sync:ocr-assets`.
- `.gitignore`: exclusión de la salida generada `public/ocr/`.
- `tsconfig.json`: comprobación de tipos.
- `index.html`: estructura accesible de la interfaz.
- `src/main.ts`: coordinación del flujo observable.
- `src/styles.css`: presentación mínima y estados visibles.
- `src/image-selection.ts`: validación y previsualización local.
- `src/ocr/ocr-engine.ts`: contrato aislado del motor OCR.
- `src/ocr/tesseract-engine.ts`: adaptación del candidato Tesseract.js autorizado para evaluación.
- `tests/`: pruebas automáticas de la lógica controlable.
- `README.md`: instrucciones reales de instalación y ejecución, cuando estén verificadas.
- `evidences/`: resultados reales, únicamente cuando existan y puedan publicarse.

No se crearán archivos auxiliares, fixtures públicos ni configuraciones adicionales sin una necesidad comprobada.

### Secuencia propuesta para Pair

- Aprobar las decisiones pendientes y los comandos de instalación.
- Preparar el toolchain mínimo sin sobrescribir la documentación existente.
- Implementar selección y previsualización con sus pruebas controlables.
- Introducir el contrato OCR y los estados de interfaz.
- Integrar el candidato OCR autorizado.
- Ejecutar pruebas automáticas y build.
- Verificar en el dispositivo, privacidad y rendimiento.
- Registrar resultados, límites y decisión sobre el candidato.

## Propuesta previa a instalación

### Clasificación de paquetes

Dependencias de ejecución:

- `tesseract.js@7.0.0`: API, worker y coordinación del OCR en navegador.
- `tesseract.js-core@7.0.0`: núcleos WebAssembly servidos desde el mismo origen.
- `@tesseract.js-data/eng@1.0.0`: modelo lingüístico `eng` servido desde el mismo origen.

Dependencias de desarrollo:

- `vite@8.4.1`: servidor, transformación y build.
- `typescript@7.0.2`: comprobación estricta mediante `tsc --noEmit`.
- `vitest@5.1.2`: pruebas de lógica determinista y dobles del adaptador OCR.

No se ejecutará `npm create vite` sobre la raíz no vacía. Durante Pair se crearán de forma controlada únicamente los archivos necesarios
equivalentes a `vanilla-ts`, preservando la documentación y configuración existentes.

### Comandos exactos propuestos

Estos comandos se ejecutaron desde la raíz del proyecto en WSL durante la Fase I, después de crear el `package.json` mínimo autorizado.

```bash
source "$HOME/.nvm/nvm.sh"
nvm exec --silent 24.18.1 npm install --save-exact \
  tesseract.js@7.0.0 \
  tesseract.js-core@7.0.0
nvm exec --silent 24.18.1 npm install --save-dev --save-exact \
  vite@8.4.1 \
  typescript@7.0.2 \
  vitest@5.1.2
```

El modelo de idioma se instalará con este comando:

```bash
nvm exec --silent 24.18.1 npm install --save-exact @tesseract.js-data/eng@1.0.0
```

La instalación modifica `package.json`, crea `package-lock.json` y `node_modules/`, y accede al registro npm. El paquete `spa` no se
instalará en este slice.

### Servicio de recursos OCR desde el mismo origen

Durante Pair se propondrá `scripts/sync-ocr-assets.mjs` para regenerar `public/ocr/` y copiar, sin descargarlos en tiempo de ejecución:

- `node_modules/tesseract.js/dist/worker.min.js` a `public/ocr/worker/worker.min.js`.
- Las variantes LSTM normal, SIMD y Relaxed SIMD `*.wasm.js` de `tesseract.js-core` a `public/ocr/core/`.
- `node_modules/@tesseract.js-data/eng/4.0.0_best_int/eng.traineddata.gz` a `public/ocr/lang/eng.traineddata.gz`.

`public/ocr/` será una salida generada y no versionada. Se propondrá añadir exactamente `public/ocr/` a `.gitignore`; el script eliminará
y reconstruirá únicamente ese directorio controlado antes de copiar los recursos aprobados.

Vite sirve `public/` desde la raíz durante desarrollo y copia sus archivos sin transformar a `dist/`. La integración utilizará:

- `workerPath: '/ocr/worker/worker.min.js'`.
- `corePath: '/ocr/core'`.
- `langPath: '/ocr/lang'`.

El worker se creará con esta configuración explícita:

```typescript
createWorker('eng', OEM.LSTM_ONLY, {
  workerPath: '/ocr/worker/worker.min.js',
  corePath: '/ocr/core',
  langPath: '/ocr/lang',
  legacyCore: false,
  legacyLang: false,
})
```

`OEM.LSTM_ONLY` selecciona el motor LSTM. Los flags `legacyCore: false` y `legacyLang: false` impiden solicitar soporte Legacy. Esta
decisión justifica copiar solo las variantes LSTM normal, SIMD y Relaxed SIMD, sin los núcleos combinados Legacy + LSTM.

Los scripts propuestos ejecutarán la sincronización automáticamente:

```json
{
  "scripts": {
    "sync:ocr-assets": "node scripts/sync-ocr-assets.mjs",
    "predev": "npm run sync:ocr-assets",
    "dev": "vite",
    "prebuild": "npm run sync:ocr-assets",
    "build": "npm run typecheck && vite build",
    "typecheck": "tsc --noEmit",
    "test": "vitest run"
  }
}
```

El script verificará que cada origen existe y fallará si falta un recurso. Solo se versionará o distribuirá el conjunto mínimo aprobado;
no se copiarán source maps ni los dos modelos lingüísticos incluidos en cada paquete.

### Impacto aproximado

Descarga del registro npm para los paquetes directos, sin contar dependencias transitivas:

- Toolchain y OCR con inglés: aproximadamente `33.1 MB` comprimidos.
- Tamaño directo descomprimido: aproximadamente `68.5 MB`, más dependencias transitivas.

Distribución estática prevista:

- Worker: aproximadamente `0.11 MB`.
- Tres variantes LSTM del core: aproximadamente `11.7 MB` en `dist/`.
- Modelo inglés seleccionado: aproximadamente `2.95 MB`.
- Primer flujo en un dispositivo: descarga aproximada de una variante core de `3.9 MB`, el worker y un modelo, además de la aplicación.
  Esto supone alrededor de `7.0 MB` antes de considerar compresión HTTP adicional y caché.

Son estimaciones obtenidas de los paquetes publicados. El build y las mediciones del dispositivo sustituirán estas cifras por resultados
reales.

### Licencias

- Vite y Vitest: MIT.
- TypeScript: Apache-2.0 e incluye `NOTICE.txt`.
- Tesseract.js y Tesseract.js Core: Apache-2.0.
- Paquete `@tesseract.js-data/eng`: declara MIT en sus metadatos npm.
- Modelos `traineddata` subyacentes: proceden de la familia oficial `tessdata` de Tesseract, publicada bajo Apache-2.0.

La instalación incorporará dependencias transitivas con sus propias licencias. Antes de publicar el slice se revisarán el lockfile y los
avisos aplicables, se conservarán las atribuciones necesarias y se registrará cualquier incompatibilidad. No se añadirá otra herramienta de
auditoría de licencias sin autorización.

Exponer el servidor con `--host` lo hace accesible desde la red configurada; en WSL2 puede requerir configuración adicional y debe limitarse
al entorno autorizado.

## Riesgos y mitigaciones

- **Precisión insuficiente:** conservar texto esperado y obtenido, no ocultar errores y decidir con evidencia si el candidato es útil.
- **Recursos remotos del OCR:** preferir recursos servidos desde el mismo origen o documentar y aprobar cualquier descarga externa.
- **Consumo de memoria:** usar un solo worker, liberarlo y observar ejecuciones repetidas.
- **Latencia móvil:** medir por separado inicialización y reconocimiento, sin prometer umbrales no aprobados.
- **Acceso desde WSL2:** comprobar el recorrido de red antes de atribuir un fallo a la aplicación.
- **Formato de galería:** garantizar JPEG y PNG; registrar otros formatos como no soportados hasta una decisión posterior.
- **Vocabulario castellano aislado:** conservar los errores observados como parte de la línea base y documentar `spa` como posible
  evaluación posterior si las evidencias demuestran un impacto relevante.
- **Falsa confianza de las pruebas:** separar dobles deterministas, motor real, dispositivo y revisión manual.
- **Privacidad aparente:** demostrar el comportamiento de red; no inferirlo solo por la arquitectura.

## Aprendizaje esperado

- Integrar un motor OCR basado en WebAssembly y workers dentro de una aplicación web convencional.
- Separar una capacidad probabilística de la lógica y los estados deterministas de la interfaz.
- Verificar privacidad mediante comportamiento observable de red.
- Medir el coste real de descarga, inicialización, tiempo de OCR y memoria en móvil.
- Evaluar una dependencia por resultados antes de adoptarla para los siguientes slices.

## Referencias

- [Backlog funcional](../../01_Gobernance/02_backlog.md)
- [Especificación del proyecto](../../01_Gobernance/01_project-specifications.md)
- [Guía de evidencias](../../../evidences/README.md)
- [Estrategia Git](../../../.ai/specific/05_project-workflows.md#5-estrategia-git-para-backlog-y-slices)
- [Instalación local de Tesseract.js](https://github.com/naptha/tesseract.js/blob/master/docs/local-installation.md)
- [API de Tesseract.js](https://github.com/naptha/tesseract.js/blob/master/docs/api.md)
- [Releases de Tesseract.js](https://github.com/naptha/tesseract.js/releases)
- [Releases de Tesseract.js Core](https://github.com/naptha/tesseract.js-core/releases)
- [Licencia de tessdata](https://github.com/tesseract-ocr/tessdata/blob/main/LICENSE)
- [Guía de Vite](https://vite.dev/guide/)
- [Recursos estáticos de Vite](https://vite.dev/guide/assets.html)
- [TypeScript en Vite](https://vite.dev/guide/features#typescript)
- [Opciones del servidor de Vite](https://vite.dev/config/server-options)
- [Guía de Vitest](https://vitest.dev/guide/)

## Resultado y aceptación

- **Resultado implementado:** pendiente.
- **Criterios verificados:** ninguno; Story no equivale a verificación.
- **Propuesta técnica previa a instalación:** aceptada por el Ninja el 2026-12-03 con las correcciones registradas.
- **Aceptación de la Story:** aprobada por el Ninja el 2026-12-03.
- **Preparación técnica de la Fase I:** completada el 2026-12-07 con configuración reproducible registrada.
- **Autorización de Pair para la Fase II:** no concedida.
- **Adopción definitiva de Tesseract.js:** no concedida; continúa como candidato de evaluación. ZEUS propondrá su adopción o
  descarte con evidencias y el Ninja tomará la decisión final al cerrar el slice.
- **Aceptación funcional del slice:** pendiente.
