"""Script de l'Orchestrateur : pilote la chaîne complète de bout en bout.

Usage : python scripts/orchestrateur.py [url_index] [n]
Ordre : Scraper -> Extracteur -> AnalysteCouleurs -> Visualiseur -> Exporteur,
avec vérification des sorties entre chaque étape (contrat agents/orchestrateur.md).
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import (CSV_POKEMON, DOSSIER_FIGURES, DOSSIER_IMAGES, DOSSIER_PAGES,
                    JSON_COULEURS, SITE, preparer_dossiers)

SCRIPTS = Path(__file__).resolve().parent
FIGURES_ATTENDUES = ["types.png", "generations.png", "regression.png",
                     "heatmaps.png", "palettes.png"]


def run(script: str, *args: str) -> None:
    cmd = [sys.executable, str(SCRIPTS / script), *args]
    print(f"[orchestrateur] {' '.join(cmd)}")
    r = subprocess.run(cmd)
    if r.returncode != 0:
        sys.exit(f"[orchestrateur] échec de {script} (code {r.returncode})")


def main() -> None:
    url = sys.argv[1] if len(sys.argv) > 1 else SITE
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    preparer_dossiers()

    run("scrape_site.py", url, str(n))
    assert (DOSSIER_PAGES / "all.html").exists(), "all.html manquant"
    nb_images = len(list(DOSSIER_IMAGES.glob("*.png")))
    print(f"[orchestrateur] cache : all.html + {nb_images} images (n={n} demandé)")

    run("extraire_fiches.py", str(n))
    import pandas as pd
    df = pd.read_csv(CSV_POKEMON)
    assert df.shape[1] == 8, f"pokemon.csv doit avoir 8 colonnes, trouvé {df.shape[1]}"
    print(f"[orchestrateur] pokemon.csv : {df.shape[0]} lignes x {df.shape[1]} colonnes")

    run("couleurs.py")
    couleurs = json.loads(JSON_COULEURS.read_text(encoding="utf-8"))
    manquants = set(df["nom"].str.lower()) - set(couleurs)
    assert not manquants, f"palettes manquantes pour : {manquants}"
    print(f"[orchestrateur] couleurs.json : {len(couleurs)} palettes, couvre tout le CSV")

    run("visualiser.py")
    for png in FIGURES_ATTENDUES:
        assert (DOSSIER_FIGURES / png).exists(), f"{png} manquant"
    print(f"[orchestrateur] {len(FIGURES_ATTENDUES)} figures PNG générées")

    exports = DOSSIER_PAGES.parent / "exports"
    exports.mkdir(parents=True, exist_ok=True)
    run("exporter.py", str(CSV_POKEMON), str(exports / "export_pokedex.csv"), "--format", "csv")
    run("exporter.py", str(JSON_COULEURS), str(exports / "export_couleurs.json"), "--format", "json")
    print("[orchestrateur] pipeline terminé, exports validés.")


if __name__ == "__main__":
    main()
