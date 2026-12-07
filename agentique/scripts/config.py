"""Constantes partagées par toute la structure agentique (DM1)."""
from pathlib import Path

# Racine du repo DM1 (agentique/scripts/config.py -> racine)
REPO_ROOT = Path(__file__).resolve().parents[2]

SITE = "https://pokemondb.net/pokedex/all"
USER_AGENT = "DM1-webscraping-educational-bot (contact: mael3316@laposte.net)"
DELAI_ROBOTS = 2  # secondes entre deux requêtes (robots.txt de pokemondb.net)
TIMEOUT = 10

DOSSIER_PAGES = REPO_ROOT / "Images_pages"
DOSSIER_IMAGES = REPO_ROOT / "donnees" / "images"
DOSSIER_DONNEES = REPO_ROOT / "donnees"
DOSSIER_FIGURES = DOSSIER_DONNEES / "figures"

CSV_POKEMON = DOSSIER_DONNEES / "pokemon.csv"
JSON_COULEURS = DOSSIER_DONNEES / "couleurs.json"

COLONNES_CSV = ["numero", "nom", "type", "generation", "taille_m", "poids_kg", "image", "texte"]


def preparer_dossiers() -> None:
    """Crée les dossiers de sortie s'ils n'existent pas (cache disque)."""
    for d in (DOSSIER_PAGES, DOSSIER_IMAGES, DOSSIER_DONNEES, DOSSIER_FIGURES):
        d.mkdir(parents=True, exist_ok=True)
