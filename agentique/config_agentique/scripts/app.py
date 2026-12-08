"""Interface streamlit de la structure agentique (point d'entrée utilisateur).

Usage : streamlit run scripts/app.py
- Prend le site en entrée, lance le scrape (scripts intermédiaires, cache disque).
- Visualisation interactive : filtres type/génération, régression, heatmaps, palettes.
- Sauvegarde des informations dans des formats contraints (CSV / JSON validés).
"""
import json
import subprocess
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import (CSV_POKEMON, DOSSIER_DONNEES, DOSSIER_FIGURES, JSON_COULEURS, SITE)

st.set_page_config(page_title="Pokédex scrapé", layout="wide")
st.title("Pokédex : du site web aux graphiques")

# --- Étape 1 : entrée du site et lancement du pipeline (scripts intermédiaires) ---
with st.sidebar:
    st.header("1. Scraper le site")
    url = st.text_input("Site à scraper", SITE)
    n = st.slider("Nombre de Pokémon", 5, 60, 60)
    if st.button("Lancer le scraping + extraction + couleurs"):
        for script, args in [
            ("scrape_site.py", [url, str(n)]),
            ("extraire_fiches.py", []),
            ("couleurs.py", []),
            ("visualiser.py", []),
        ]:
            st.info(f"Exécution de {script} ...")
            subprocess.run([sys.executable, str(Path(__file__).parent / script), *args],
                           check=True)
        st.success("Pipeline terminé (cache disque conservé).")

# --- Étape 2 : visualisation interactive ---
if not CSV_POKEMON.exists():
    st.warning("Aucun résultat encore scrapé : lancez d'abord le pipeline dans la barre "
               "latérale (les pages déjà téléchargées sont réutilisées).")
    st.stop()

df = pd.read_csv(CSV_POKEMON)
couleurs = json.loads(JSON_COULEURS.read_text(encoding="utf-8")) if JSON_COULEURS.exists() else {}

st.header("2. Visualisation interactive")
col_f1, col_f2 = st.columns(2)
with col_f1:
    types_dispo = sorted({t for ts in df["type"] for t in ts.split("/")})
    type_choisi = st.multiselect("Filtrer par type", types_dispo, default=types_dispo)
with col_f2:
    gen_dispo = sorted(df["generation"].dropna().unique().astype(int))
    gen_choisie = st.multiselect("Filtrer par génération", gen_dispo, default=gen_dispo)

mask = df["generation"].isin(gen_choisie) & df["type"].apply(
    lambda t: any(x in type_choisi for x in t.split("/")))
df_f = df[mask]
st.write(f"**{len(df_f)} Pokémon** après filtrage")
st.dataframe(df_f.drop(columns=["texte"]))

onglet_fig, onglet_palettes = st.tabs(["Figures générées", "Palettes de couleurs"])
with onglet_fig:
    for png in sorted(DOSSIER_FIGURES.glob("*.png")):
        st.image(str(png), caption=png.name)
with onglet_palettes:
    nom = st.selectbox("Pokémon", sorted(couleurs))
    if nom in couleurs:
        st.write(f"Couleurs principales de **{nom}** :")
        cols = st.columns(len(couleurs[nom]))
        for col, (r, g, b) in zip(cols, couleurs[nom]):
            col.markdown(
                f'<div style="background-color: rgb({r},{g},{b}); padding: 40px; '
                f'border-radius: 8px; text-align: center;">RGB({r}, {g}, {b})</div>',
                unsafe_allow_html=True)

# --- Étape 3 : sauvegarde dans des formats contraints ---
st.header("3. Sauvegarder (formats contraints)")
format_choisi = st.radio("Format d'export", ["csv", "json"], horizontal=True)
if st.button("Valider et exporter"):
    src = CSV_POKEMON if format_choisi == "csv" else JSON_COULEURS
    dest = DOSSIER_DONNEES.parent / "exports" / f"export_pokedex.{format_choisi}"
    dest.parent.mkdir(exist_ok=True)
    code = subprocess.run(
        [sys.executable, str(Path(__file__).parent / "exporter.py"),
         str(src), str(dest), "--format", format_choisi]).returncode
    if code == 0:
        st.success(f"Export validé : {dest}")
        st.download_button("Télécharger", dest.read_bytes(), file_name=dest.name)
    else:
        st.error("Validation échouée : export refusé (le fichier cible n'a pas été modifié).")
