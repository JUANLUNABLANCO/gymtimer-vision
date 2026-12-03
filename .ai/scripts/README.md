# Scripts locales

## Validación de Markdown

El proyecto incluye el validador local `validate-markdown.py`. En WSL, su wrapper selecciona el runtime compartido de Node mediante NVM sin
alterar el shell actual ni consultar la `.nvmrc` del proyecto.

Desde WSL, en la raíz del taller:

```bash
bash .ai/scripts/validate_markdown/validate-markdown.sh README.md AGENTS.md
```

Para más documentos, indicar sus rutas explícitamente; no pasar archivos privados ni históricos por defecto.
El wrapper no descarga ni instala herramientas. Requiere Python 3, NVM, Node.js `24.18.1` y `markdownlint-cli2` `0.24.0` ya instalados en la
distribución Ubuntu compartida. Un código `3` indica una dependencia ausente y no equivale a una validación correcta.
La configuración del proyecto está en `.markdownlint.json`.

## Generación de la estructura

El script `structure/generate-structure.sh` genera `docs/structure.md` mediante GNU `tree`. Puede invocarse desde cualquier directorio del
repositorio y excluye dependencias, resultados generados, cachés, configuración de editores, Git y contenido privado.

Desde WSL, en la raíz del taller:

```bash
bash .ai/scripts/structure/generate-structure.sh
```

El comando sobrescribe `docs/structure.md` con el árbol actual de la documentación y una envoltura Markdown válida.
