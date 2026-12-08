# Agent : Visualiseur

## Rôle
Produit toutes les représentations graphiques du projet et expose l'interface interactive.
Deux sorties : les figures statiques (PNG) et l'application **streamlit** qui les rend
interactives (filtres par type/génération, sélection d'un Pokémon pour voir sa palette).

## Entrées
- `donnees/pokemon.csv`, `donnees/couleurs.json`, `donnees/images/*.png`

## Sorties
- `donnees/figures/types.png`, `generations.png`, `regression.png`, `palettes.png`,
  `heatmaps.png`
- Interface : `streamlit run scripts/app.py`

## Scripts appelés
- `python scripts/visualiser.py` (figures statiques)
- `streamlit run scripts/app.py` (interface interactive)

## Skills utilisés
- `skills/dataviz-seaborn.md`
- `skills/palette-couleurs.md` (pour la planche palettes)

## Règles (héritées du DM)
- Chaque fonction de graphe **renvoie `fig`** (`fig, ax = plt.subplots(...) ; return fig`),
  jamais de `plt.show()` seul.
- Titres et axes **en français**.
- Graphes du DM : barres horizontales des types (doubles types éclatés avec `explode`),
  barres verticales par génération, `sns.regplot` poids/taille en brut puis en log10,
  heatmaps taille/poids moyennes par génération × type, planche palettes (bonus).

## Justification
Regroupe tout ce qui touche à l'affichage : cohérence visuelle garantie (mêmes règles pour
toutes les figures) et point d'entrée unique pour l'utilisateur via streamlit.
