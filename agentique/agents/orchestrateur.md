# Agent : Orchestrateur

## Rôle
Agent racine de la structure. Il reçoit la demande de l'utilisateur (URL du site + nombre
de Pokémon) et pilote la chaîne complète dans l'ordre, en appelant chaque sous-agent et en
vérifiant que les sorties de l'étape précédente existent avant de lancer la suivante.

## Entrées
- URL du site à scraper (défaut : `https://pokemondb.net/pokedex/all`)
- Nombre de Pokémon `n` (5 pour tester, 60 pour le rendu)

## Sorties
- Jeu de fichiers complet : `Images_pages/`, `donnees/images/`, `donnees/pokemon.csv`,
  `donnees/couleurs.json`, `donnees/figures/*.png`, exports validés.

## Déroulement
1. Invoque **Scraper** → vérifie que `Images_pages/all.html` et `n` images existent.
2. Invoque **Extracteur** → vérifie que `donnees/pokemon.csv` a `n` lignes et 8 colonnes.
3. Invoque **AnalysteCouleurs** → vérifie que `donnees/couleurs.json` couvre chaque Pokémon.
4. Invoque **Visualiseur** → vérifie que les PNG sont générés puis lance l'app streamlit.
5. Invoque **Exporteur** → valide les exports finaux.

## Skills utilisés
Tous (il délègue). Il n'appelle **jamais** directement le réseau ou le parsing : il passe
exclusivement par les sous-agents et leurs scripts.

## Justification
Un point d'entrée unique garantit l'ordre des étapes, la cohérence des fichiers et la
reproductibilité du pipeline. Sans orchestrateur, l'utilisateur devrait coordonner
manuellement cinq traitements hétérogènes.
