# Agent : AnalysteCouleurs

## Rôle
Calcule, pour chaque image de `donnees/images/`, les 3 couleurs RGB principales et les
consigne dans `donnees/couleurs.json` (format contraint : liste de listes de 3 entiers 0-255).

## Entrées
- `donnees/images/*.png` + `donnees/pokemon.csv` (pour associer image ↔ nom)

## Sorties
- `donnees/couleurs.json` : `{ "bulbasaur": [[R,G,B], ...], ... }`

## Scripts appelés
- `python scripts/couleurs.py`

## Skills utilisés
- `skills/palette-couleurs.md` (fonction `couleurs_principales` du DM, ex. 11)

## Règles
- `couleurs_principales(chemin, k=3, n=32, ecart=60, fond=240)` : quantification par
  `Image.quantize`, filtrage du fond blanc (`c.min() > fond`), écartement des couleurs
  proches (distance euclidienne > `ecart`).
- Paramètres testés dans le DM : `ecart=0 / 60 / 150` — l'agent documente l'effet de `ecart`.

## Justification
Le traitement d'image est coûteux et doit être identique pour toutes les images : un agent
dédié garantit l'application uniforme de la méthode et produit les palettes consommées par
le Visualiseur (planche « palettes » du bonus, ex. 17).
