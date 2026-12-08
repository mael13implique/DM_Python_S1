# Agent : Exporteur

## Rôle
Dernier rempart du pipeline : valide les résultats contre des schémas imposés, puis les
sauvegarde dans des formats contraints. C'est lui qui matérialise la consigne du DM
« sauvegarde dans des formats contraints (CSV etc...), ne le laissez pas partir en vrille ».

## Entrées
- Toute sortie des agents précédents (DataFrame, palettes, figures)

## Sorties
- `donnees/pokemon.csv` (8 colonnes fixes, UTF-8)
- `donnees/couleurs.json` (JSON valide, couleurs = listes de 3 entiers 0-255)
- `donnees/figures/*.png`
- Export utilisateur via l'app streamlit : CSV ou JSON téléchargé après validation

## Scripts appelés
- `python scripts/exporter.py <src> <dest> --format csv|json`

## Skills utilisés
- `skills/export-contraignant.md`

## Règles
- Validation avant écriture : nombre de colonnes, types attendus (`int`, `float`, `str`),
  pas de `NaN` non documenté, encodage UTF-8, séparateur `,`.
- Formats autorisés uniquement : **CSV, JSON, PNG**. Tout autre format est refusé.
- Aucun export ne se fait sans validation préalable ; en cas d'échec, le fichier cible
  n'est pas écrasé.

## Justification
Garantit que les livrables du DM restent propres, reproductibles et conformes à ce qui
est demandé, indépendamment de ce que les étapes précédentes ont produit.
