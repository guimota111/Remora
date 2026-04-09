#!/usr/bin/env python3
"""
build.py — Script de empacotamento do Remora usando PyInstaller.

Gera um único executável portátil (.exe no Windows) que inclui:
  • O interpretador Python + todas as dependências (Flet, etc.)
  • Os scripts AHK em scripts_ahk/
  • Os assets em assets/

Uso:
    python build.py              # build padrão
    python build.py --debug      # mantém console aberto para debug
    python build.py --clean      # limpa build/ e dist/ antes de compilar
"""

import argparse
import os
import shutil
import subprocess
import sys

# ──────────────────────────────────────────────────────────────────────
# Paths
# ──────────────────────────────────────────────────────────────────────
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(ROOT, "src")
AHK_DIR = os.path.join(ROOT, "scripts_ahk")
ASSETS_DIR = os.path.join(ROOT, "assets")
BUILD_DIR = os.path.join(ROOT, "build")
DIST_DIR = os.path.join(ROOT, "dist")
ENTRY_POINT = os.path.join(SRC_DIR, "main.py")
APP_NAME = "Remora"

# Separator for --add-data: ; on Windows, : on POSIX
SEP = ";" if sys.platform == "win32" else ":"


def clean() -> None:
    """Remove previous build artefacts."""
    for directory in (BUILD_DIR, DIST_DIR):
        if os.path.exists(directory):
            print(f"  Removing {directory}…")
            shutil.rmtree(directory)
    # Remove .spec file
    spec = os.path.join(ROOT, f"{APP_NAME}.spec")
    if os.path.exists(spec):
        os.remove(spec)
    print("  Clean done.\n")


def check_pyinstaller() -> None:
    try:
        import PyInstaller  # noqa: F401
    except ImportError:
        print("PyInstaller não encontrado. Instalando…")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])


def build(debug: bool = False) -> None:
    check_pyinstaller()

    os.makedirs(DIST_DIR, exist_ok=True)

    # --add-data arguments (src is relative to project root)
    add_data = []
    if os.path.exists(AHK_DIR):
        add_data += ["--add-data", f"{AHK_DIR}{SEP}scripts_ahk"]
    if os.path.exists(ASSETS_DIR):
        add_data += ["--add-data", f"{ASSETS_DIR}{SEP}assets"]
    # Bundle src/ modules so imports work inside the frozen exe
    add_data += ["--add-data", f"{SRC_DIR}{SEP}src"]

    hidden_imports = [
        "--hidden-import=flet_core",
        "--hidden-import=flet_runtime",
        "--hidden-import=views.dashboard_view",
        "--hidden-import=views.tnm_view",
        "--hidden-import=views.cap_view",
        "--hidden-import=views.codes_view",
        "--hidden-import=data.tnm_data",
        "--hidden-import=data.codes_data",
        "--hidden-import=data.cap_data",
        "--hidden-import=bridge.ahk_bridge",
        "--hidden-import=utils.resources",
        "--hidden-import=utils.theme",
    ]

    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--name", APP_NAME,
        "--distpath", DIST_DIR,
        "--workpath", os.path.join(BUILD_DIR, "pyinstaller"),
        "--specpath", BUILD_DIR,
    ]

    if not debug:
        cmd.append("--windowed")  # no console window on Windows

    # Icon (optional)
    icon_path = os.path.join(ASSETS_DIR, "icon.ico")
    if os.path.exists(icon_path):
        cmd += ["--icon", icon_path]

    cmd += add_data
    cmd += hidden_imports
    cmd += [ENTRY_POINT]

    print("=" * 60)
    print(f"  Building {APP_NAME}  ({'debug' if debug else 'release'})")
    print("=" * 60)
    print()

    result = subprocess.run(cmd, cwd=ROOT)

    if result.returncode == 0:
        exe = os.path.join(
            DIST_DIR,
            f"{APP_NAME}.exe" if sys.platform == "win32" else APP_NAME,
        )
        size_mb = os.path.getsize(exe) / 1024 / 1024 if os.path.exists(exe) else 0
        print()
        print("=" * 60)
        print(f"  ✓  Build bem-sucedido!")
        print(f"     Arquivo: {exe}")
        print(f"     Tamanho: {size_mb:.1f} MB")
        print("=" * 60)
    else:
        print()
        print(f"  ✗  Build falhou (código {result.returncode})")
        sys.exit(1)


# ──────────────────────────────────────────────────────────────────────
# CLI
# ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build script do Remora")
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Mantém o console aberto para depuração",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="Remove artefatos anteriores antes de compilar",
    )
    args = parser.parse_args()

    if args.clean:
        print("Limpando artefatos anteriores…")
        clean()

    build(debug=args.debug)
