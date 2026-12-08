# Report — exécution de la structure agentique DM1

## Ce qui a été fait

Chaîne complète de `AGENTS.md` exécutée en créant et invoquant les 5 sous-agents dans l'ordre de l'Orchestrateur (n = 60, choix « rendu »), chacun adossé à son skill :

```
Scraper → Extracteur → AnalysteCouleurs → Visualiseur → Exporteur
```

Tous les résultats sont dans `agentique/config_agentique/resultats_agentique/` (créé en parallèle de `agents/`, `skills/`, `scripts/` — aucun fichier existant modifié ou supprimé, rien écrit hors de `config_agentique`) :

```
resultats_agentique/
├── Images_pages/            61 HTML (all.html + 60 fiches, cache disque respecté, 0 échec réseau)
├── donnees/
│   ├── pokemon.csv          60 lignes × 8 colonnes, 0 NaN, générations 1–9
│   ├── couleurs.json        60 palettes × 3 couleurs RGB valides (0–255), couvre tout le CSV
│   ├── images/              60 PNG
│   └── figures/             types, generations, regression, heatmaps, palettes (5 PNG)
├── exports/                 export_pokedex.csv + export_couleurs.json (validés, identiques aux sources)
└── _pilote.py, _run_app.py, extraire_fiches_resultats.py, planche_palettes.py  (outils de pilotage)
```

Vérifications de l'Orchestrateur satisfaites : 60 images, CSV 60×8, `couleurs.json` couvre chaque Pokémon, PNG générés, exports validés (test négatif de l'Exporteur : code retour 1, destination non écrasée). L'app streamlit a été lancée avec succès (HTTP 200 sur `localhost:8501`, streamlit installé dans `resultats_agentique/_libs_streamlit` car absent du venv) puis arrêtée proprement.

## Données manquantes ou incohérentes dans la structure

| Problème | Détail | Proposition |
|---|---|---|
| `README_AGENTIQUE.md` absent | Listé dans l'arborescence d'`AGENTS.md` mais jamais créé | L'écrire (description détaillée pour le rendu du DM) |
| Aucun script d'orchestration | `agents/orchestrateur.md` décrit le pilotage de la chaîne, mais aucun `scripts/orchestrateur.py` n'existe | Ajouter un `orchestrateur.py` exécutant les 5 scripts dans l'ordre avec les vérifications décrites |
| `scripts/extraire_fiches.py` cassé sur le site actuel | `KeyError: 'Name'` (la ligne « Name » n'existe plus dans `vitals-table` ; le nom est dans `<main><h1>`) et `get_text(strip=True)` produit un texte sans espaces, ce qui fait échouer la regex de génération | Lire le nom via `main h1`, utiliser `get_text(" ", strip=True)` (variante testée : `extraire_fiches_resultats.py`) |
| `scripts/couleurs.py` cassé | `getcolors()` sur image `quantize()` renvoie des index entiers (`TypeError`), et le filtre du fond blanc est inversé (`min(c) <= 240` ne garde que le blanc) | Reconvertir en RGB après `quantize`, inverser la condition du fond |
| `palettes.png` jamais produit par `visualiser.py` | Le skill `export-contraignant` l'impose comme nom fixe, mais le script renvoie à l'app « à la demande » | Générer la planche palettes dans `visualiser.py` (fait ici via `planche_palettes.py`) |
| `config.py` écrit hors du dossier | `REPO_ROOT = parents[2]` = `agentique/` : les scripts créent `Images_pages/` et `donnees/` hors de `config_agentique` | Rendre la racine paramétrable (variable d'env) ou la pointer vers `config_agentique` |
| `streamlit` non installé | Absent de `pyproject.toml` et du venv, `app.py` inutilisable tel quel | Ajouter `streamlit` aux dépendances |
| Compteur de lignes incohérent | L'Orchestrateur exige « n lignes » dans le CSV, mais `extraire_fiches.py` extrait toutes les pages du cache | Ne retenir que les n URL choisies, ou assouplir la vérification |
| Clés de `couleurs.json` ambiguës | Le skill montre des clés en minuscules (`"bulbasaur"`), le script utilise le nom affiché (`"Bulbasaur"`) | Normaliser la casse dans le schéma |
| `exports/` en chemin relatif | Dans `app.py`, la destination dépend du répertoire de lancement de streamlit | Ancrer `exports/` sur `DOSSIER_DONNEES` |

## Données superfluelles

- `resultats_agentique/_libs_streamlit/` (~100 Mo de dépendances streamlit) alourdit le dossier de résultats — à déplacer dans un venv dédié hors des livrables.
- `resultats_agentique/extraire_fiches_corrige.py` (créé par le sous-agent Extracteur) est superflu et produit un CSV dégradé (texte sans espaces, chemins d'image vers `Images_pages/`) — remplacé par `extraire_fiches_resultats.py`, dont le CSV a été re-vérifié (60×8, 0 NaN, 60/60 images valides).

## Remarque

Le `git status` montre des suppressions `agentique/...` pré-existantes (les fichiers suivis ont été déplacés dans `config_agentique/` avant cette session) — aucun fichier existant n'a été modifié ou supprimé pendant l'exécution.
