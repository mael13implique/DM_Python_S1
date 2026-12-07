# Skill : export-contraignant

Validation + sauvegarde dans des formats stricts. Matérialise la consigne du DM :
« permettre de sauvegarder les informations dans des formats contraints (CSV etc...),
ne le laissez pas partir en vrille ».

## Quand l'utiliser
Agent Exporteur, et bouton « Télécharger » de l'app streamlit.

## Schémas imposés
| Fichier | Format | Contraintes |
|---|---|---|
| `donnees/pokemon.csv` | CSV UTF-8, séparateur `,` | exactement 8 colonnes : `numero,nom,type,generation,taille_m,poids_kg,image,texte` ; `numero`/`generation` entiers, `taille_m`/`poids_kg` floats |
| `donnees/couleurs.json` | JSON | objet `{ nom: [[R,G,B], ...] }`, entiers 0-255, au plus 3 couleurs par entrée |
| `donnees/figures/*.png` | PNG | noms fixes : `types.png`, `generations.png`, `regression.png`, `palettes.png`, `heatmaps.png` |

## Règles
- Validation **avant** écriture ; en cas d'échec, le fichier cible n'est pas écrasé.
- Formats autorisés : CSV, JSON, PNG uniquement. Tout le reste est refusé.
- Pas de colonne libre, pas de format propriétaire.

## Contrat
- Entrée : chemin source + destination + `--format csv|json`.
- Sortie : fichier écrit + rapport de validation (OK / erreurs), code retour 0 ou 1.

## Script associé
`scripts/exporter.py`.
