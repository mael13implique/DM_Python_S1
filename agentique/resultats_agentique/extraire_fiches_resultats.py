"""Extracteur (variante de scripts/extraire_fiches.py adaptée au HTML actuel de pokemondb.net).

Même contrat que le skill parsing-html.md : 8 colonnes fixes, texte = <p> directement
sous <main>, génération via regex, fiche via vitals-table. Ne modifie aucun fichier
existant ; lit seulement le cache resultats_agentique/Images_pages/.
Corrections minimales par rapport au script d'origine :
- nom lu dans <main><h1> (la ligne "Name" n'existe plus dans vitals-table) ;
- get_text(" ", strip=True) pour conserver les espaces entre les mots ;
- image pointant vers donnees/images/ (comme prévu par le schéma).
"""
import re
import sys
from pathlib import Path
from urllib.parse import urljoin

import pandas as pd
from bs4 import BeautifulSoup

RES = Path(__file__).resolve().parent
DOSSIER_PAGES = RES / "Images_pages"
DOSSIER_IMAGES = RES / "donnees" / "images"
CSV_POKEMON = RES / "donnees" / "pokemon.csv"
SITE = "https://pokemondb.net/pokedex/all"
COLONNES_CSV = ["numero", "nom", "type", "generation", "taille_m", "poids_kg", "image", "texte"]


def extraire_texte(soup: BeautifulSoup) -> str:
    main = soup.find("main")
    if main is None:
        return ""
    return " ".join(p.get_text(" ", strip=True) for p in main.find_all("p", recursive=False))


def extraire_generation(texte: str) -> int | None:
    m = re.search(r"introduced in Generation (\d+)", texte)
    return int(m.group(1)) if m else None


def extraire_fiche(url: str) -> dict | None:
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


def main() -> None:
    index = (DOSSIER_PAGES / "all.html").read_text(encoding="utf-8")
    soup = BeautifulSoup(index, "html.parser")
    base = SITE.rsplit("/", 1)[0]
    adresses = list(dict.fromkeys(urljoin(base, a["href"]) for a in soup.select("a.ent-name")))
    fiches = [f for f in (extraire_fiche(u) for u in adresses) if f is not None]
    df = pd.DataFrame(fiches, columns=COLONNES_CSV)
    df.to_csv(CSV_POKEMON, index=False, encoding="utf-8")
    print(f"[extracteur] {CSV_POKEMON} : {df.shape[0]} lignes, {df.shape[1]} colonnes")
    print(df.isna().sum().to_string())


if __name__ == "__main__":
    main()
