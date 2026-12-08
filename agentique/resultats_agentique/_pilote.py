"""Pilote : exécute un script de scripts/ en redirigeant config.REPO_ROOT vers
resultats_agentique (sans modifier aucun fichier existant de config_agentique).

Usage : python _pilote.py <nom_du_script.py> [args...]
Exemple : python _pilote.py scrape_site.py https://pokemondb.net/pokedex/all 60
"""
import runpy
import sys
import types
from pathlib import Path

RES = Path(__file__).resolve().parent
SCRIPTS = RES.parent / "scripts"

config = types.ModuleType("config")
config.REPO_ROOT = RES
config.SITE = "https://pokemondb.net/pokedex/all"
config.USER_AGENT = "DM1-webscraping-educational-bot (contact: mael3316@laposte.net)"
config.DELAI_ROBOTS = 2
config.TIMEOUT = 10
config.DOSSIER_PAGES = RES / "Images_pages"
config.DOSSIER_IMAGES = RES / "donnees" / "images"
config.DOSSIER_DONNEES = RES / "donnees"
config.DOSSIER_FIGURES = RES / "donnees" / "figures"
config.CSV_POKEMON = RES / "donnees" / "pokemon.csv"
config.JSON_COULEURS = RES / "donnees" / "couleurs.json"
config.COLONNES_CSV = ["numero", "nom", "type", "generation", "taille_m",
                       "poids_kg", "image", "texte"]


def preparer_dossiers() -> None:
    for d in (config.DOSSIER_PAGES, config.DOSSIER_IMAGES,
              config.DOSSIER_DONNEES, config.DOSSIER_FIGURES):
        d.mkdir(parents=True, exist_ok=True)


config.preparer_dossiers = preparer_dossiers
sys.modules["config"] = config  # vu par `from config import ...` des scripts
sys.path.insert(0, str(SCRIPTS))

script = sys.argv[1]
sys.argv = [str(SCRIPTS / script)] + sys.argv[2:]
runpy.run_path(str(SCRIPTS / script), run_name="__main__")
