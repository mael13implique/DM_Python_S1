"""Script de l'Exporteur : validation puis export en formats contraints (CSV/JSON/PNG).

Usage : python scripts/exporter.py <src> <dest> --format csv|json
Refuse tout format hors CSV/JSON et n'écrase jamais la destination si la validation échoue.
"""
import argparse
import json
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import COLONNES_CSV

FORMATS_AUTORISES = {"csv", "json"}


def valider_csv(df: pd.DataFrame) -> list[str]:
    """Vérifie le schéma fixe du DM : 8 colonnes, types attendus."""
    erreurs = []
    if list(df.columns) != COLONNES_CSV:
        erreurs.append(f"colonnes attendues {COLONNES_CSV}, trouvées {list(df.columns)}")
    for col in ("numero", "generation"):
        if col in df and not pd.api.types.is_integer_dtype(df[col].dropna()):
            erreurs.append(f"{col} doit être entier")
    for col in ("taille_m", "poids_kg"):
        if col in df and not pd.api.types.is_float_dtype(df[col]):
            erreurs.append(f"{col} doit être flottant")
    return erreurs


def valider_json_couleurs(data) -> list[str]:
    """Vérifie { nom: [[R,G,B], ...] } avec des entiers 0-255, au plus 3 couleurs."""
    erreurs = []
    if not isinstance(data, dict):
        return ["le JSON doit être un objet { nom: palettes }"]
    for nom, palette in data.items():
        if not isinstance(palette, list) or len(palette) > 3:
            erreurs.append(f"{nom} : au plus 3 couleurs attendues")
        for c in palette if isinstance(palette, list) else []:
            if (not isinstance(c, list) or len(c) != 3
                    or not all(isinstance(v, int) and 0 <= v <= 255 for v in c)):
                erreurs.append(f"{nom} : couleur invalide {c}")
    return erreurs


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("src")
    parser.add_argument("dest")
    parser.add_argument("--format", required=True, choices=sorted(FORMATS_AUTORISES))
    args = parser.parse_args()

    src, dest = Path(args.src), Path(args.dest)
    if args.format == "csv":
        df = pd.read_csv(src)
        erreurs = valider_csv(df)
        if erreurs:
            print("[exporteur] validation CSV échouée :", *erreurs, sep="\n  ")
            return 1
        df.to_csv(dest, index=False, encoding="utf-8")
    else:
        data = json.loads(src.read_text(encoding="utf-8"))
        erreurs = valider_json_couleurs(data)
        if erreurs:
            print("[exporteur] validation JSON échouée :", *erreurs, sep="\n  ")
            return 1
        dest.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[exporteur] export validé -> {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
