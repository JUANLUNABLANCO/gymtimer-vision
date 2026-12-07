# Technology stack

## Estado general

La Fase I de `01-ocr-local` instaló y comprobó las seis dependencias aprobadas. La implementación no se ha iniciado y Tesseract.js continúa
siendo un candidato de evaluación, no una tecnología adoptada definitivamente.

## Entorno reproducible

- **Node.js:** `24.18.1`, gestionado mediante NVM en WSL.
- **npm:** `11.16.0`.
- **Lockfile:** `package-lock.json` con `lockfileVersion` 3 y las seis versiones directas fijadas exactamente.

Desde la raíz del proyecto en WSL, este procedimiento recupera las dependencias exactas del lockfile:

```bash
source "$HOME/.nvm/nvm.sh"
nvm install 24.18.1
nvm exec --silent 24.18.1 node --version
nvm exec --silent 24.18.1 npm --version
nvm exec --silent 24.18.1 npm ci
nvm exec --silent 24.18.1 npm ls --depth=0
```

`npm ci` elimina y reconstruye `node_modules/` desde el lockfile sin modificar `package.json` ni `package-lock.json`. npm puede informar de
que el script opcional de Tesseract.js no está autorizado; la preparación no requiere aprobarlo.

## HTML

- **Función:** estructura semántica de la interfaz web.
- **Versión verificada:** estándar web implementado por el navegador; no utiliza una versión de paquete.
- **Estado:** aprobado para la interfaz mínima; implementación pendiente.

## CSS

- **Función:** presentación y estados visibles de la interfaz.
- **Versión verificada:** estándar web implementado por el navegador; no utiliza una versión de paquete.
- **Estado:** aprobado para la interfaz mínima; implementación pendiente.

## TypeScript

- **Función:** lógica de aplicación, contratos y comprobación estática de tipos.
- **Versión verificada:** `7.0.2`.
- **Estado:** instalada; configuración estricta e implementación pendientes de la Fase II.

## Vite

- **Función:** servidor de desarrollo, transformación y build de la aplicación web sin framework de interfaz.
- **Versión verificada:** `8.4.1`.
- **Estado:** instalada; configuración y uso pendientes de la Fase II.

## Vitest

- **Función:** pruebas automáticas de la lógica controlable y dobles del adaptador OCR.
- **Versión verificada:** `5.1.2`.
- **Estado:** instalada; configuración y pruebas pendientes de la Fase II. No sustituye las pruebas del motor OCR real.

## Tesseract.js

- **Función:** candidato para ejecutar OCR local dentro del navegador.
- **Versión verificada:** `7.0.0`, junto con `tesseract.js-core@7.0.0` y `@tesseract.js-data/eng@1.0.0`.
- **Estado:** instalado únicamente para evaluación; no está adoptado definitivamente.

## Web Workers y WebAssembly

- **Función:** ejecutar el motor OCR fuera del hilo principal mediante un worker y cargar su núcleo WebAssembly desde el mismo origen.
- **Versión verificada:** capacidades del navegador sin versión de paquete independiente; la compatibilidad real debe comprobarse en el
  dispositivo de referencia.
- **Estado:** mecanismo aprobado para la evaluación; funcionamiento, rendimiento y estabilidad pendientes de verificación móvil.

## Chrome móvil

- **Función:** navegador objetivo para ejecutar y verificar el flujo completo en el teléfono de referencia.
- **Versión verificada:** pendiente de registrar en el dispositivo real.
- **Estado:** entorno objetivo aprobado; compatibilidad efectiva pendiente de prueba.

## Referencias

- [Decisiones técnicas](./03_technical-decisions.md)
- [Slice 01 — OCR local](../02_Slices/01-ocr-local.md)
