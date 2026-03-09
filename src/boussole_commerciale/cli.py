from __future__ import annotations

import subprocess
import sys

from .config import RACINE_PROJET
from .data_generator import principal as generer_jeu_donnees


def lancer_dash() -> None:
    subprocess.run([sys.executable, str(RACINE_PROJET / "app_dash.py"), *sys.argv[1:]], check=True)


def generer_donnees() -> None:
    generer_jeu_donnees()
