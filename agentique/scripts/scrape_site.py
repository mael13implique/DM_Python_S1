"""Script du Scraper : télécharge les pages HTML et les images avec cache disque.

Usage : python scripts/scrape_site.py [url_index] [n]
Respecte robots.txt (2 s entre requêtes) et ne re-télécharge jamais un fichier existant.
"""
import sys
import time
from pathlib import Path
from urllib.parse import urljoin

import numpy as np
import requests
from bs4 import BeautifulSoup
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import (DELAI_ROBOTS, DOSSIER_IMAGES, DOSSIER_PAGES, SITE, TIMEOUT,
                    USER_AGENT, preparer_dossiers)


def demander(url: str, stream: bool = False):
    """Requête HTTP avec User-Agent, délai robots.txt et timeout. None si statut != 200."""
    time.sleep(DELAI_ROBOTS)
    r = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=TIMEOUT, stream=stream)
    if r.status_code != 200:
        print(f"[scraper] statut {r.status_code} pour {url}")
        return None
    return r


def recuperer_page(url: str, chemin: Path) -> str | None:
    """Renvoie le HTML de url ; lit le cache disque si le fichier existe déjà."""
    if chemin.exists():
        return chemin.read_text(encoding="utf-8")
    r = demander(url)
    if r is None:
        return None
    chemin.write_text(r.text, encoding="utf-8")
    return r.text


def liste_pokemon(url_index: str = SITE) -> list[str]:
    """Adresses complètes des fiches Pokémon (liens ent-name), sans doublons."""
    html = recuperer_page(url_index, DOSSIER_PAGES / "all.html")
    soup = BeautifulSoup(html, "html.parser")
    base = url_index.rsplit("/", 1)[0]
    liens = [urljoin(base, a["href"]) for a in soup.select("a.ent-name")]
    return list(dict.fromkeys(liens))


def choisir(adresses: list[str], n: int) -> list[str]:
    """n adresses régulièrement espacées (np.linspace) pour couvrir toutes les générations."""
    idx = np.linspace(0, len(adresses) - 1, n).round().astype(int)
    return [adresses[i] for i in idx]


def page(url: str) -> BeautifulSoup | None:
    """Fiche sous forme de soupe BeautifulSoup, mise en cache dans Images_pages/."""
    nom = url.rstrip("/").rsplit("/", 1)[-1]
    html = recuperer_page(url, DOSSIER_PAGES / f"{nom}.html")
    return BeautifulSoup(html, "html.parser") if html else None


def telecharger_image(soup: BeautifulSoup, chemin: Path) -> str | None:
    """Enregistre la première balise <img> de <main> ; cache disque si déjà téléchargée."""
    if chemin.exists():
        return str(chemin)
    img = soup.select_one("main img")
    if img is None or not img.get("src"):
        return None
    r = demander(urljoin(SITE, img["src"]), stream=True)
    if r is None:
        return None
    with Image.open(r.raw) as im:
        im.save(chemin)
    return str(chemin)


def main() -> None:
    url_index = sys.argv[1] if len(sys.argv) > 1 else SITE
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    preparer_dossiers()
    adresses = choisir(liste_pokemon(url_index), n)
    for url in adresses:
        soup = page(url)
        if soup is None:
            continue
        nom = url.rstrip("/").rsplit("/", 1)[-1]
        telecharger_image(soup, DOSSIER_IMAGES / f"{nom}.png")
        print(f"[scraper] {nom} ok")


if __name__ == "__main__":
    main()
