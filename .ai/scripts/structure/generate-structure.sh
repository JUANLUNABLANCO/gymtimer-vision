#!/usr/bin/env bash

set -euo pipefail

# Genera el inventario visual del taller desde cualquier directorio.
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
PROJECT_ROOT="$(cd -- "$SCRIPT_DIR/../../.." && pwd -P)"
DOCS_DIR="$PROJECT_ROOT/docs"
OUTPUT_FILE="$DOCS_DIR/structure.md"

command -v tree >/dev/null 2>&1 || {
  printf 'ERROR (3): GNU tree no está disponible en WSL.\n' >&2
  exit 3
}

cd -- "$DOCS_DIR"

{
  printf '# Estructura documental\n\n```text\n'
  tree -a --dirsfirst \
    -I 'node_modules|dist|build|out|coverage|.next|.nuxt|.output|.cache|.turbo|.parcel-cache|.vite|.angular|.venv|venv|__pycache__|.pytest_cache|.mypy_cache|.ruff_cache|.tox|.git|.vscode|.idea|vendor|target|tmp|temp|.DS_Store|private' \
    --prune
  printf '```\n'
} > "$OUTPUT_FILE"

printf 'Estructura actualizada: %s\n' "$OUTPUT_FILE"
