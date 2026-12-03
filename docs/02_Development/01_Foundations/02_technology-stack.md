# Technology stack

## Estado general

La Story de `01-ocr-local` está aprobada, pero no se han instalado dependencias ni iniciado la implementación. Las versiones indicadas se
verificaron el 2026-12-03 durante la preparación técnica del slice; su aprobación no equivale a instalación ni adopción definitiva.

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
- **Estado:** aprobada con configuración estricta para el primer slice; instalación pendiente.

## Vite

- **Función:** servidor de desarrollo, transformación y build de la aplicación web sin framework de interfaz.
- **Versión verificada:** `8.4.1`.
- **Estado:** aprobada para el primer slice; instalación pendiente.

## Vitest

- **Función:** pruebas automáticas de la lógica controlable y dobles del adaptador OCR.
- **Versión verificada:** `5.1.2`.
- **Estado:** aprobada para el primer slice; instalación pendiente. No sustituye las pruebas del motor OCR real.

## Tesseract.js

- **Función:** candidato para ejecutar OCR local dentro del navegador.
- **Versión verificada:** `7.0.0`, junto con `tesseract.js-core@7.0.0` y `@tesseract.js-data/eng@1.0.0`.
- **Estado:** autorizado únicamente para evaluación; no está instalado ni adoptado definitivamente.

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
