"""Version corrigée de scripts/couleurs.py (fichier original non modifié).

Bug corrigé : quantize() renvoie une image en mode 'P' (index de palette),
getcolors() donnait alors (count, index:int). On reconvertit en RGB avant
getcolors() pour obtenir de vrais triplets [R, G, B].
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image

# Redirige la config vers resultats_agentique (comme _pilote.py)
SCRIPTS = Path("/home/ma-l/Documents/Master 1/Chartes/Python/DM1/agentique/config_agentique/scripts")
sys.path.insert(0, str(SCRIPTS))
import config as _cfg

RESULTATS = Path("/home/ma-l/Documents/Master 1/Chartes/Python/DM1/agentique/config_agentique/resultats_agentique")
_cfg.REPO_ROOT = RESULTATS
_cfg.DOSSIER_PAGES = RESULTATS / "Images_pages"
_cfg.DOSSIER_IMAGES = RESULTATS / "donnees" / "images"
_cfg.DOSSIER_DONNEES = RESULTATS / "donnees"
_cfg.DOSSIER_FIGURES = RESULTATS / "donnees" / "figures"
_cfg.CSV_POKEMON = _cfg.DOSSIER_DONNEES / "pokemon.csv"
_cfg.JSON_COULEURS = _cfg.DOSSIER_DONNEES / "couleurs.json"

CSV_POKEMON = _cfg.CSV_POKEMON
JSON_COULEURS = _cfg.JSON_COULEURS


def couleurs_principales(chemin: str, k: int = 3, n: int = 32,
                         ecart: float = 60, fond: int = 240) -> list[list[int]]:
    """Au plus k couleurs RGB principales, éloignées (distance > ecart), hors fond blanc."""
    with Image.open(chemin) as im:
        im = im.convert("RGB").quantize(colors=n).convert("RGB")  # <- fix : retour en RGB
        comptes = sorted(im.getcolors(maxcolors=n * n), key=lambda c: c[0], reverse=True)
    palette: list[list[int]] = []
    for _, c in comptes:
        c = [int(v) for v in c]
        if c and min(c) >= fond:  # fond blanc (proche de 255) à exclure
            continue
        if all(np.linalg.norm(np.array(c) - np.array(p)) > ecart for p in palette):
            palette.append(c)
        if len(palette) == k:
            break
    return palette


def main() -> None:
    df = pd.read_csv(CSV_POKEMON)
    resultat: dict[str, list[list[int]]] = {}
    for _, row in df.iterrows():
        image = Path(row["image"])
        if image.exists():
            resultat[row["nom"]] = couleurs_principales(str(image))
    JSON_COULEURS.write_text(json.dumps(resultat, ensure_ascii=False, indent=2),
                             encoding="utf-8")
    print(f"[couleurs] {JSON_COULEURS} : {len(resultat)} palettes")


if __name__ == "__main__":
    main()
