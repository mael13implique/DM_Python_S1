"""Lance l'app streamlit (scripts/app.py) avec config redirigé vers resultats_agentique."""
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
sys.modules["config"] = config
sys.path.insert(0, str(SCRIPTS))

from streamlit.web import cli as stcli

sys.argv = ["streamlit", "run", str(SCRIPTS / "app.py"),
            "--server.headless", "true", "--server.port", "8501",
            "--global.developmentMode", "false"]
stcli.main()
