"""Script de l'AnalysteCouleurs : images -> 3 couleurs principales -> donnees/couleurs.json.

Usage : python scripts/couleurs.py
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import CSV_POKEMON, JSON_COULEURS, preparer_dossiers


def couleurs_principales(chemin: str, k: int = 3, n: int = 32,
                         ecart: float = 60, fond: int = 240) -> list[list[int]]:
    """Au plus k couleurs RGB principales, éloignées (distance > ecart), hors fond blanc."""
    with Image.open(chemin) as im:
        im = im.convert("RGB").quantize(colors=n).convert("RGB")
        comptes = sorted(im.getcolors(maxcolors=n * n), key=lambda c: c[0], reverse=True)
    palette: list[list[int]] = []
    for _, c in comptes:
        c = list(c)
        if c and min(c) > fond:  # fond blanc à exclure
            continue
        if all(np.linalg.norm(np.array(c) - np.array(p)) > ecart for p in palette):
            palette.append(c)
        if len(palette) == k:
            break
    return palette


def main() -> None:
    preparer_dossiers()
    df = pd.read_csv(CSV_POKEMON)
    resultat: dict[str, list[list[int]]] = {}
    for _, row in df.iterrows():
        image = Path(row["image"])
        if image.exists():
            resultat[row["nom"].lower()] = couleurs_principales(str(image))
    JSON_COULEURS.write_text(json.dumps(resultat, ensure_ascii=False, indent=2),
                             encoding="utf-8")
    print(f"[couleurs] {JSON_COULEURS} : {len(resultat)} palettes")


if __name__ == "__main__":
    main()
