"""Script de l'Extracteur : pages HTML locales -> donnees/pokemon.csv (8 colonnes fixes).

Usage : python scripts/extraire_fiches.py
Aucune requête réseau : lit exclusivement le cache Images_pages/.
"""
import re
import sys
from pathlib import Path

import pandas as pd
from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import (COLONNES_CSV, CSV_POKEMON, DOSSIER_IMAGES, DOSSIER_PAGES,
                    SITE, preparer_dossiers)


def extraire_texte(soup: BeautifulSoup) -> str:
    """Balises <p> directement sous <main>, réunies en une chaîne (séparateur espace)."""
    main = soup.find("main")
    if main is None:
        return ""
    return " ".join(p.get_text(" ", strip=True) for p in main.find_all("p", recursive=False))


def extraire_generation(texte: str) -> int | None:
    """Numéro de génération via regex, ou None."""
    m = re.search(r"introduced in Generation (\d+)", texte)
    return int(m.group(1)) if m else None


def extraire_fiche(url: str) -> dict | None:
    """Extrait la fiche vitals-table d'une page HTML locale. None si page manquante."""
    nom = url.rstrip("/").rsplit("/", 1)[-1]
    chemin_html = DOSSIER_PAGES / f"{nom}.html"
    if not chemin_html.exists():
        return None
    soup = BeautifulSoup(chemin_html.read_text(encoding="utf-8"), "html.parser")
    table = soup.select_one("table.vitals-table")
    if table is None:
        return None
    lignes = {tr.find("th").get_text(strip=True): tr.find("td")
              for tr in table.find_all("tr")}
    numero = int(lignes["National №"].get_text(strip=True))
    h1 = soup.find("main").find("h1")
    nom_pkm = h1.get_text(" ", strip=True) if h1 else nom
    type_pkm = "/".join(a.get_text(strip=True) for a in lignes["Type"].find_all("a"))
    taille_m = float(re.search(r"([\d.]+)\s*m", lignes["Height"].get_text()).group(1))
    poids_kg = float(re.search(r"([\d.]+)\s*kg", lignes["Weight"].get_text()).group(1))
    texte = extraire_texte(soup)
    return {
        "numero": numero,
        "nom": nom_pkm,
        "type": type_pkm,
        "generation": extraire_generation(texte),
        "taille_m": taille_m,
        "poids_kg": poids_kg,
        "image": str(DOSSIER_IMAGES / f"{nom}.png"),
        "texte": texte,
    }


def construire_df(adresses: list[str]) -> pd.DataFrame:
    """Une ligne par Pokémon, en sautant les None."""
    fiches = [f for f in (extraire_fiche(u) for u in adresses) if f is not None]
    return pd.DataFrame(fiches, columns=COLONNES_CSV)


def main() -> None:
    import numpy as np
    n = int(sys.argv[1]) if len(sys.argv) > 1 else None
    preparer_dossiers()
    index = (DOSSIER_PAGES / "all.html").read_text(encoding="utf-8")
    from bs4 import BeautifulSoup as BS
    from urllib.parse import urljoin
    base = SITE.rsplit("/", 1)[0]
    soup = BS(index, "html.parser")
    adresses = list(dict.fromkeys(urljoin(base, a["href"]) for a in soup.select("a.ent-name")))
    if n is not None:
        idx = np.linspace(0, len(adresses) - 1, n).round().astype(int)
        adresses = [adresses[i] for i in idx]
    df = construire_df(adresses)
    df.to_csv(CSV_POKEMON, index=False, encoding="utf-8")
    print(f"[extracteur] {CSV_POKEMON} : {df.shape[0]} lignes, {df.shape[1]} colonnes")
    print(df.isna().sum().to_string())


if __name__ == "__main__":
    main()
