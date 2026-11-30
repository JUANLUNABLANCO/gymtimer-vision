# Fix Markdown

## Cuándo utilizarlo

Al crear o corregir Markdown, leer `.ai/generic/04_markdown.md` y `.markdownlint.json`.

## Validación

Desde la raíz del proyecto en WSL o Bash:

```bash
bash .ai/scripts/validate_markdown/validate-markdown.sh <archivo.md> [otro.md]
```

El script exige un `markdownlint-cli2` ya instalado, sin descargar paquetes automáticamente.
Si falta, informar y solicitar aprobación antes de instalar nada.

Corregir únicamente errores reales, respetando el contenido y enlaces. Volver a validar.
No aplicar `--fix` ciegamente ni modificar originales históricos no autorizados.
