# Arquitectura — GymTimer Vision

## Objetivo funcional

Fotografía seleccionada en Chrome móvil → OCR local → texto → intérprete TypeScript → JSON.

## Condiciones

- HTML, CSS y TypeScript.
- Tesseract.js es un candidato pendiente de validación, no una dependencia confirmada.
- Sin backend de procesamiento, base de datos, Docker, SaaS ni cronómetro funcional.
- Evidenciar que la fotografía no se envía fuera del dispositivo.
- Separar OCR probabilístico, reglas deterministas y contrato JSON.

La estructura del código, las herramientas de build y el contrato JSON se concretan por slice autorizado.
La especificación funcional canónica se conserva en
[`docs/01_Gobernance/01_project-specifications.md`](../../docs/01_Gobernance/01_project-specifications.md).
