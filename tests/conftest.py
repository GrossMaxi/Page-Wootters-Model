"""Pytest-Konfiguration: macht das ``src``-Layout ohne Installation importierbar.

Ergänzt ``src/`` im Suchpfad, damit ``import paw_zeit`` auch dann funktioniert,
wenn das Paket nicht via ``pip install -e .`` installiert wurde.
"""

import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))
