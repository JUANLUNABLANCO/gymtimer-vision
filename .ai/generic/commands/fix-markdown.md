# Fix Markdown

## Cuándo utilizarlo

Al crear o corregir Markdown, leer `.ai/generic/04_markdown.md` y `.markdownlint.json`.

## Validación

Desde la raíz del proyecto en WSL o Bash:

```bash
bash .ai/scripts/validate_markdown/validate-markdown.sh <archivo.md> [otro.md]
```

En WSL, el wrapper carga NVM y ejecuta el `markdownlint-cli2` compartido con Node.js `24.18.1` dentro de su propio proceso. No consulta la
`.nvmrc` del proyecto ni modifica el Node del shell actual.

Desde PowerShell, WSL conserva el directorio del proyecto:

```powershell
wsl.exe -d Ubuntu -- bash .ai/scripts/validate_markdown/validate-markdown.sh <archivo.md> [otro.md]
```

El flujo ordinario no descarga paquetes. Si falta WSL, NVM, Node o Markdownlint, informar del código `3`; no instalar nada sin aprobación.

Corregir únicamente errores reales, respetando el contenido y enlaces. Volver a validar.
No aplicar `--fix` ciegamente ni modificar originales históricos no autorizados.
