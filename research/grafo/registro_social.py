#!/usr/bin/env python3
"""Nombre anterior del archivo social (2026-12-09 a 2026-12-25). Ahora es research/grafo/archivo_social.py, que guarda
prensa y redes en research/fuentes/archivo_social.md. Este archivo solo reenvía, para que no se rompa una rutina vieja."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from archivo_social import *  # noqa: F401,F403,E402
from archivo_social import main  # noqa: E402

if __name__ == "__main__":
    main()
