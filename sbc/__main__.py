"""Punto de entrada del proyecto."""

import runpy
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))


def main():
    runpy.run_path(str(RAIZ / "main.py"), run_name="__main__")


if __name__ == "__main__":
    main()
