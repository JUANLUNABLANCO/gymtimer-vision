#!/usr/bin/env bash

set -euo pipefail

# Entrada Bash/WSL para el validador Markdown portable del taller.
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
python_command="${GYMTIMER_PYTHON_COMMAND:-python3}"
shared_node_version="${GYMTIMER_MARKDOWNLINT_NODE_VERSION:-24.18.1}"
shared_nvm_dir="${GYMTIMER_MARKDOWNLINT_NVM_DIR:-$HOME/.nvm}"

command -v "$python_command" >/dev/null 2>&1 || {
  printf 'ERROR (3): Python 3 no está disponible: %s\n' "$python_command" >&2
  exit 3
}

use_direct_runtime=false
for argument in "$@"; do
  case "$argument" in
    --help|--runner|--runner=*)
      use_direct_runtime=true
      ;;
  esac
done

if [[ -n "${WSL_DISTRO_NAME:-}" && "$use_direct_runtime" == false ]]; then
  nvm_script="$shared_nvm_dir/nvm.sh"
  if [[ ! -r "$nvm_script" ]]; then
    printf 'ERROR (3): NVM compartido no está disponible: %s\n' "$nvm_script" >&2
    exit 3
  fi

  # El runtime compartido se limita a este proceso y no consulta `.nvmrc`.
  # shellcheck source=/dev/null
  . "$nvm_script"
  command -v nvm >/dev/null 2>&1 || {
    printf 'ERROR (3): NVM no pudo cargarse desde: %s\n' "$nvm_script" >&2
    exit 3
  }

  resolved_node="$(nvm version "$shared_node_version" 2>/dev/null || true)"
  if [[ -z "$resolved_node" || "$resolved_node" == "N/A" ]]; then
    printf 'ERROR (3): Node compartido no está instalado en NVM: %s\n' \
      "$shared_node_version" >&2
    exit 3
  fi

  set +e
  nvm exec --silent "$shared_node_version" \
    "$python_command" "$SCRIPT_DIR/validate-markdown.py" "$@"
  status=$?
  set -e
  exit "$status"
fi

exec "$python_command" "$SCRIPT_DIR/validate-markdown.py" "$@"
