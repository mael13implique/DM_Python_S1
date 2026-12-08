# Skill : palette-couleurs

Méthode des couleurs principales du DM (exercice 11, fonction fournie à expliquer), appliquée
uniformément à toutes les images.

## Quand l'utiliser
Agent AnalysteCouleurs, et Visualiseur pour la planche « palettes » (bonus ex. 17).

## Algorithme (fonction `couleurs_principales(chemin, k=3, n=32, ecart=60, fond=240)`)
1. Ouvrir l'image (PIL), la convertir en RGB.
2. `quantize(colors=n)` : réduire à `n=32` couleurs par k-means.
3. Compter les occurrences de chaque couleur.
4. Trier par compte décroissant, garder les `k=3` premières.
5. Exclure le fond blanc : `c.min() > fond` (240).
6. Écarter les couleurs trop proches : distance euclidienne `np.linalg.norm` > `ecart` (60).

## Paramètre clé
`ecart` contrôle la diversité de la palette : `ecart=0` garde les 3 plus fréquentes même si
proches, `ecart=150` force des couleurs très distinctes (ex. 12 du DM).

## Contrat
- Entrée : chemin d'une image PNG.
- Sortie : liste d'au plus `k` couleurs `[[R, G, B], ...]` (entiers 0-255).

## Script associé
`scripts/couleurs.py`.
