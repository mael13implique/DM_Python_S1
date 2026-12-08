"""Planche palettes (bonus ex. 17) : illustrations + palettes d'un type choisi.
Produit donnees/figures/palettes.png (nom fixe exigé par le skill export-contraignant).
Règles dataviz-seaborn : return fig, titres en français, pas de plt.show().
"""
import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from PIL import Image

RES = Path(__file__).resolve().parent
TYPE_CHOISI = "Fire"

df = pd.read_csv(RES / "donnees/pokemon.csv")
couleurs = json.loads((RES / "donnees/couleurs.json").read_text(encoding="utf-8"))
sel = df[df["type"].str.contains(TYPE_CHOISI)].head(6)

fig, axes = plt.subplots(2, len(sel), figsize=(2.2 * len(sel), 4.6))
if len(sel) == 1:
    axes = axes.reshape(2, 1)
for col, (_, row) in enumerate(sel.iterrows()):
    with Image.open(row["image"]) as im:
        axes[0, col].imshow(im.convert("RGB"))
    axes[0, col].set_title(row["nom"], fontsize=9)
    axes[0, col].axis("off")
    palette = couleurs.get(row["nom"], [])
    axb = axes[1, col]
    axb.axis("off")
    for j, (r, g, b) in enumerate(palette):
        axb.add_patch(plt.Rectangle((j / max(len(palette), 1), 0), 1 / max(len(palette), 1), 1,
                                    color=(r / 255, g / 255, b / 255)))
fig.suptitle(f"Illustrations et palettes des Pokémon de type {TYPE_CHOISI}", fontsize=12)
fig.tight_layout()
fig.savefig(RES / "donnees/figures/palettes.png", bbox_inches="tight")
plt.close(fig)
print(f"[visualiseur] palettes.png ({len(sel)} Pokémon de type {TYPE_CHOISI})")
