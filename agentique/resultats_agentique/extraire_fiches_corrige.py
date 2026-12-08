"""Script corrigé de l'Extracteur : pages HTML locales -> donnees/pokemon.csv (8 colonnes fixes).
Correction : le nom du Pokémon est lu dans <h1>, pas dans la table vitals-table.
"""
import re
import sys
from pathlib import Path

import pandas as pd
from bs4 import BeautifulSoup

BASE = Path(__file__).resolve().parent
DOSSIER_PAGES = BASE / "Images_pages"
DOSSIER_IMAGES = BASE / "Images_pages"
DOSSIER_DONNEES = BASE / "donnees"
DOSSIER_DONNEES.mkdir(parents=True, exist_ok=True)
CSV_POKEMON = DOSSIER_DONNEES / "pokemon.csv"
SITE = "https://pokemondb.net/pokedex/all"
COLONNES_CSV = ["numero", "nom", "type", "generation", "taille_m", "poids_kg", "image", "texte"]


def extraire_texte(soup: BeautifulSoup) -> str:
    main = soup.find("main")
    if main is None:
        return ""
    return " ".join(p.get_text(strip=True) for p in main.find_all("p", recursive=False))


def extraire_generation(texte: str):
    m = re.search(r"introduced in\s*Generation\s*(\d+)", texte)
    return int(m.group(1)) if m else None


def extraire_fiche(url: str):
    nom_fichier = url.rstrip("/").rsplit("/", 1)[-1]
    chemin_html = DOSSIER_PAGES / f"{nom_fichier}.html"
    if not chemin_html.exists():
        return None
    soup = BeautifulSoup(chemin_html.read_text(encoding="utf-8"), "html.parser")
    table = soup.select_one("table.vitals-table")
    if table is None:
        return None
    lignes = {}
    for tr in table.find_all("tr"):
        th = tr.find("th")
        td = tr.find("td")
        if th and td:
            lignes[th.get_text(strip=True)] = td
    numero = int(lignes["National №"].get_text(strip=True))
    h1 = soup.find("h1")
    nom_pkm = h1.get_text(strip=True) if h1 else nom_fichier.capitalize()
    type_pkm = "/".join(a.get_text(strip=True) for a in lignes["Type"].find_all("a"))
    if not type_pkm:
        type_pkm = lignes["Type"].get_text(strip=True)
    m_h = re.search(r"([\d.]+)\s*m", lignes["Height"].get_text())
    taille_m = float(m_h.group(1)) if m_h else None
    m_w = re.search(r"([\d.]+)\s*kg", lignes["Weight"].get_text())
    poids_kg = float(m_w.group(1)) if m_w else None
    texte = extraire_texte(soup)
    return {
        "numero": numero,
        "nom": nom_pkm,
        "type": type_pkm,
        "generation": extraire_generation(texte),
        "taille_m": taille_m,
        "poids_kg": poids_kg,
        "image": str(DOSSIER_IMAGES / f"{nom_fichier}.png"),
        "texte": texte,
    }


def construire_df(adresses):
    fiches = [f for f in (extraire_fiche(u) for u in adresses) if f is not None]
    return pd.DataFrame(fiches, columns=COLONNES_CSV)


def main():
    index = (DOSSIER_PAGES / "all.html").read_text(encoding="utf-8")
    from urllib.parse import urljoin
    base = SITE.rsplit("/", 1)[0]
    soup = BeautifulSoup(index, "html.parser")
    adresses = list(dict.fromkeys(urljoin(base, a["href"]) for a in soup.select("a.ent-name")))
    df = construire_df(adresses)
    df.to_csv(CSV_POKEMON, index=False, encoding="utf-8")
    print(f"[extracteur] {CSV_POKEMON} : {df.shape[0]} lignes, {df.shape[1]} colonnes")
    print("--- 3 premières lignes ---")
    print(df.head(3).to_string())
    print("--- isna ---")
    print(df.isna().sum().to_string())


if __name__ == "__main__":
    main()
