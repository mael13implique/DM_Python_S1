"""Script du Visualiseur : DataFrame -> figures PNG (titres en français, return fig).

Usage : python scripts/visualiser.py
"""
import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import CSV_POKEMON, DOSSIER_FIGURES, JSON_COULEURS, preparer_dossiers


def graphe_types(df: pd.DataFrame):
    """Barres horizontales du nombre de Pokémon par type (doubles types éclatés)."""
    types = df["type"].str.split("/").explode().value_counts().sort_values()
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.barh(types.index, types.values)
    ax.set_xlabel("Nombre de Pokémon")
    ax.set_ylabel("Type")
    ax.set_title("Répartition des types de Pokémon")
    return fig


def graphe_generations(df: pd.DataFrame):
    """Barres verticales du nombre de Pokémon par génération."""
    gen = df["generation"].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(gen.index.astype(str), gen.values)
    ax.set_xlabel("Génération")
    ax.set_ylabel("Nombre de Pokémon")
    ax.set_title("Répartition par génération")
    return fig


def graphe_regression(df: pd.DataFrame):
    """Régression poids vs taille, en valeurs brutes puis en log10."""
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    sns.regplot(data=df, x="taille_m", y="poids_kg", ax=axes[0])
    axes[0].set_title("Poids en fonction de la taille (brut)")
    log_df = df.assign(taille_m=np.log10(df["taille_m"]), poids_kg=np.log10(df["poids_kg"]))
    sns.regplot(data=log_df, x="taille_m", y="poids_kg", ax=axes[1])
    axes[1].set_title("Poids en fonction de la taille (log10)")
    for ax in axes:
        ax.set_xlabel("Taille (m)" if ax is axes[0] else "log10(taille)")
        ax.set_ylabel("Poids (kg)" if ax is axes[0] else "log10(poids)")
    fig.tight_layout()
    return fig


def graphe_heatmaps(df: pd.DataFrame):
    """Deux cartes de chaleur : taille et poids moyens par génération x type."""
    df1 = df.assign(type=df["type"].str.split("/").str[0])
    pivot_t = df1.pivot_table(index="generation", columns="type", values="taille_m", aggfunc="mean")
    pivot_p = df1.pivot_table(index="generation", columns="type", values="poids_kg", aggfunc="mean")
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    sns.heatmap(pivot_t, annot=True, fmt=".2f", ax=axes[0], cmap="YlGnBu")
    axes[0].set_title("Taille moyenne (m) par génération et type")
    sns.heatmap(pivot_p, annot=True, fmt=".1f", ax=axes[1], cmap="YlOrRd")
    axes[1].set_title("Poids moyen (kg) par génération et type")
    fig.tight_layout()
    return fig


def main() -> None:
    preparer_dossiers()
    df = pd.read_csv(CSV_POKEMON)
    figures = {
        "types.png": graphe_types(df),
        "generations.png": graphe_generations(df),
        "regression.png": graphe_regression(df),
        "heatmaps.png": graphe_heatmaps(df),
    }
    for nom, fig in figures.items():
        fig.savefig(DOSSIER_FIGURES / nom, bbox_inches="tight")
        plt.close(fig)
        print(f"[visualiseur] {DOSSIER_FIGURES / nom}")
    # La planche palettes (bonus) est générée par l'app streamlit à la demande.
    _ = JSON_COULEURS  # les palettes servent dans app.py


if __name__ == "__main__":
    main()
