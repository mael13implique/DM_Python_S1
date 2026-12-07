# Skill : parsing-html

Extraction ciblée depuis les pages pokemondb.net avec BeautifulSoup (cours 6).

## Quand l'utiliser
Agent Extracteur, sur les fichiers locaux de `Images_pages/` — jamais de requête réseau ici.

## Règles
- Texte introductif : balises `<p>` **directement** sous `<main>` (pas les imbriquées).
- Génération : regex `introduced in Generation (\d+)` sur le texte → `int` ou `None`.
- Fiche : tableau `<table class="vitals-table">` → `numero` (int), `nom`, `type`
  (joint par `/`), `taille_m` (float, m), `poids_kg` (float, kg uniquement), `image`, `texte`.
- Page manquante → `None`, et la ligne est sautée dans le DataFrame final.

## Contrat
- Entrée : chemin d'une page `.html` locale (ou son URL pour le nommage).
- Sortie : dictionnaire à 8 clés, ou `None`.

## Script associé
`scripts/extraire_fiches.py` (fonctions `extraire_texte`, `extraire_generation`,
`extraire_fiche`, `construire_df` du DM).
