#!/usr/bin/env python3
"""Valida archivos Markdown sin descargar dependencias de forma implícita."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys


MARKDOWNLINT_VERSION = "0.24.0"
MARKDOWNLINT_CONFIG = ".markdownlint.json"
EXIT_LINT = 1
EXIT_USAGE = 2
EXIT_DEPENDENCY = 3


class ValidationUsageError(ValueError):
    """Indica argumentos o entradas no válidos."""


class DependencyError(RuntimeError):
    """Indica que no existe un ejecutable apto para validar."""


def project_root() -> Path:
    """Resuelve la raíz del proyecto desde la ubicación portable del script."""

    return Path(__file__).resolve().parents[3]


def markdownlint_config() -> Path:
    """Resuelve la configuración Markdown canónica del proyecto."""

    config = project_root() / MARKDOWNLINT_CONFIG
    if not config.is_file():
        raise ValidationUsageError(
            f"No existe la configuración Markdown del proyecto: {config}"
        )
    return config.resolve()


def executable_candidates(name: str) -> tuple[str, ...]:
    """Devuelve nombres compatibles con POSIX y Windows."""

    return (name, f"{name}.cmd") if os.name == "nt" else (name,)


def resolve_explicit_runner(value: str) -> list[str]:
    """Resuelve un ejecutable solicitado sin usar un shell."""

    candidate = Path(value).expanduser()
    if candidate.is_file():
        return [str(candidate.resolve())]
    discovered = shutil.which(value)
    if discovered:
        return [discovered]
    raise DependencyError(f"No existe el ejecutable indicado por --runner: {value}")


def find_installed_runner() -> list[str] | None:
    """Busca markdownlint-cli2 en PATH o node_modules locales conocidos."""

    direct_names = (
        ("markdownlint-cli2.exe",)
        if os.name == "nt"
        else executable_candidates("markdownlint-cli2")
    )
    for name in direct_names:
        discovered = shutil.which(name)
        if discovered:
            return [discovered]

    for root in (Path.cwd(), project_root()):
        if os.name == "nt":
            node = shutil.which("node.exe") or shutil.which("node")
            candidate = (
                root
                / "node_modules"
                / "markdownlint-cli2"
                / "markdownlint-cli2.js"
            )
            if node and candidate.is_file():
                return [node, str(candidate.resolve())]
        else:
            candidate = root / "node_modules" / ".bin" / "markdownlint-cli2"
            if candidate.is_file():
                return [str(candidate.resolve())]
    return None


def find_npx() -> list[str]:
    """Localiza npx sin depender de un wrapper batch en Windows."""

    for name in executable_candidates("npx"):
        discovered = shutil.which(name)
        if discovered:
            if os.name == "nt" and discovered.casefold().endswith(".cmd"):
                installation = Path(discovered).resolve().parent
                node = installation / "node.exe"
                cli = installation / "node_modules" / "npm" / "bin" / "npx-cli.js"
                if node.is_file() and cli.is_file():
                    return [str(node), str(cli)]
                continue
            return [discovered]
    raise DependencyError("npx no está disponible para --allow-download")


def resolve_runner(explicit: str | None, allow_download: bool) -> list[str]:
    """Selecciona una instalación existente o un npx autorizado y versionado."""

    if explicit and allow_download:
        raise ValidationUsageError(
            "--runner y --allow-download no pueden utilizarse conjuntamente"
        )
    if explicit:
        return resolve_explicit_runner(explicit)

    installed = find_installed_runner()
    if installed:
        return installed
    if allow_download:
        return [
            *find_npx(),
            "--yes",
            "--offline=false",
            f"markdownlint-cli2@{MARKDOWNLINT_VERSION}",
        ]
    raise DependencyError(
        "markdownlint-cli2 no está instalado. Instálelo o repita con "
        "--allow-download para autorizar npx de forma explícita."
    )


def validate_inputs(values: list[str]) -> list[Path]:
    """Valida archivos directos y devuelve rutas absolutas."""

    paths: list[Path] = []
    for value in values:
        path = Path(value).expanduser()
        if path.suffix.casefold() != ".md":
            raise ValidationUsageError(f"El archivo no usa extensión .md: {value}")
        if not path.exists():
            raise ValidationUsageError(f"No existe el archivo Markdown: {value}")
        if not path.is_file():
            raise ValidationUsageError(f"La entrada no es un archivo: {value}")
        paths.append(path.resolve())
    return paths


def build_validation_command(
    runner: list[str],
    paths: list[Path],
    config: Path,
) -> list[str]:
    """Construye la invocación con archivos y configuración explícitos."""

    return [
        *runner,
        *(str(path) for path in paths),
        "--config",
        str(config),
    ]


def build_runner_environment(
    use_system_ca: bool,
    platform_name: str | None = None,
) -> dict[str, str] | None:
    """Aísla la confianza del sistema en el subproceso autorizado de Windows."""

    if not use_system_ca:
        return None
    current_platform = platform_name if platform_name is not None else os.name
    if current_platform != "nt":
        raise ValidationUsageError(
            "--use-system-ca solo está disponible en Windows"
        )
    environment = os.environ.copy()
    environment["NODE_USE_SYSTEM_CA"] = "1"
    return environment


def build_parser() -> argparse.ArgumentParser:
    """Construye el contrato CLI."""

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--runner",
        metavar="EJECUTABLE",
        help="Ejecutable markdownlint-cli2 ya instalado; nunca se interpreta con shell.",
    )
    parser.add_argument(
        "--allow-download",
        action="store_true",
        help=(
            "Autoriza a npx a obtener temporalmente markdownlint-cli2 "
            f"{MARKDOWNLINT_VERSION}."
        ),
    )
    parser.add_argument(
        "--use-system-ca",
        action="store_true",
        help=(
            "En Windows, añade las CA confiables del sistema solo al "
            "subproceso Node/npm."
        ),
    )
    parser.add_argument("files", nargs="+", metavar="ARCHIVO.md")
    return parser


def main(arguments: list[str] | None = None) -> int:
    """Valida entradas, ejecuta markdownlint-cli2 y conserva sus códigos."""

    parser = build_parser()
    options = parser.parse_args(arguments if arguments is not None else sys.argv[1:])
    try:
        paths = validate_inputs(options.files)
        config = markdownlint_config()
        runner = resolve_runner(options.runner, options.allow_download)
        runner_environment = build_runner_environment(options.use_system_ca)
    except ValidationUsageError as error:
        print(f"ERROR ({EXIT_USAGE}): {error}", file=sys.stderr)
        return EXIT_USAGE
    except DependencyError as error:
        print(f"ERROR ({EXIT_DEPENDENCY}): {error}", file=sys.stderr)
        return EXIT_DEPENDENCY

    if options.allow_download:
        print(
            "INFO: descarga temporal autorizada: "
            f"markdownlint-cli2 {MARKDOWNLINT_VERSION}"
        )
    if options.use_system_ca:
        print("INFO: CA del sistema autorizadas solo para el subproceso de Windows.")
    print(f"Validando Markdown: {len(paths)} archivo(s)...", flush=True)
    try:
        completed = subprocess.run(
            build_validation_command(runner, paths, config),
            check=False,
            cwd=project_root(),
            env=runner_environment,
        )
    except OSError as error:
        print(
            f"ERROR ({EXIT_DEPENDENCY}): no se pudo ejecutar el validador: {error}",
            file=sys.stderr,
        )
        return EXIT_DEPENDENCY

    if completed.returncode == 0:
        print("OK: Markdown validado sin errores.")
        return 0
    if completed.returncode in (EXIT_LINT, EXIT_USAGE):
        return completed.returncode
    print(
        f"ERROR ({completed.returncode}): markdownlint-cli2 terminó con un código inesperado.",
        file=sys.stderr,
    )
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
