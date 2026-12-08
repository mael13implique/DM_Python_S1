# Agent : Extracteur

## Rôle
Transforme les pages HTML téléchargées (cache local `Images_pages/`) en un tableau structuré
unique : `donnees/pokemon.csv`, une ligne par Pokémon, 8 colonnes fixes.

## Entrées
- Dossier `Images_pages/*.html` (produit par le Scraper)

## Sorties
- `donnees/pokemon.csv` avec le schéma contraint :
  `numero, nom, type, generation, taille_m, poids_kg, image, texte`

## Scripts appelés
- `python scripts/extraire_fiches.py` (parcours du cache, aucune requête réseau)

## Skills utilisés
- `skills/parsing-html.md`

## Règles (héritées du DM)
- `extraire_texte` : balises `<p>` **directement** sous `<main>`.
- `extraire_generation` : regex sur « introduced in Generation N. » → `int` ou `None`.
- `extraire_fiche` : tableau `vitals-table` → numero, nom, type (`Fire/Flying`),
  taille en m, poids en kg uniquement, chemin image, texte ; `None` si page manquante.
- `construire_df` : sauter les `None`, vérifier avec `df.isna().sum()`.

## Justification
Séparer « télécharger » et « comprendre » rend le parsing testable hors-ligne sur le cache
HTML et produit un format unique (le CSV) que tous les agents suivants consomment sans
reparser le HTML.
