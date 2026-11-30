# Validación de Markdown

El proyecto incluye el validador local `validate-markdown.py`.
Requiere Python 3 y `markdownlint-cli2` instalado y accesible en `PATH`.

Desde la raíz del taller:

```bash
bash .ai/scripts/validate_markdown/validate-markdown.sh README.md AGENTS.md
```

Para más documentos, indicar sus rutas explícitamente; no pasar archivos privados ni históricos por defecto.
El wrapper no descarga ni instala herramientas. Un fallo de dependencia no equivale a una validación correcta.
La configuración del proyecto está en `.markdownlint.json`.
