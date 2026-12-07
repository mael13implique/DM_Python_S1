# Skill : dataviz-seaborn

Règles de visualisation héritées des cours 4-5 et du DM : pattern `return fig`, français,
seaborn pour les graphiques avancés.

## Quand l'utiliser
Agent Visualiseur, pour toute figure produite (statique ou affichée dans streamlit).

## Règles
- Toujours `fig, ax = plt.subplots(...)` puis `return fig` — jamais de `plt.show()` seul.
- Titres et axes **en français**.
- Graphes du DM :
  - `graphe_types` : barres horizontales, doubles types éclatés (`str.split("/")` + `explode`),
    tri décroissant.
  - `graphe_generations` : barres verticales par génération.
  - `graphe_regression` : `sns.regplot` poids vs taille, en brut puis en `log10` (sous-figures
    côte à côte).
  - `graphe_palettes` (bonus) : planche 2 lignes, illustrations + palettes d'un type choisi.
  - `graphe_taille_poids` (bonus) : deux heatmaps seaborn (taille moyenne et poids moyen
    par génération × type).

## Contrat
- Entrée : DataFrame `pokemon` (+ palettes pour le bonus).
- Sortie : objet `Figure` matplotlib (ou figure streamlit pour l'app).

## Script associé
`scripts/visualiser.py` et `scripts/app.py`.
