# Structure agentique DM1 — README

Ce dossier contient une structure agentique qui fait tourner le pipeline complet du DM :
du site web jusqu'aux exports validés, en appelant des sous-agents dans un ordre imposé.

## Pipeline

```
URL du site ──► [Scraper] ──► pages HTML + images (cache disque)
                    │
                    ▼
              [Extracteur] ──► pokemon.csv (schéma fixe, 8 colonnes)
                    │
                    ▼
              [AnalysteCouleurs] ──► palettes RGB par Pokémon (couleurs.json)
                    │
                    ▼
              [Visualiseur] ──► figures + app streamlit interactive
                    │
                    ▼
              [Exporteur] ──► exports validés (CSV / JSON contraints)
```

L'**Orchestrateur** (`scripts/orchestrateur.py`) pilote la chaîne de bout en bout :

```bash
python scripts/orchestrateur.py https://pokemondb.net/pokedex/all 60
```

L'**app streamlit** reste le point d'entrée interactif :

```bash
streamlit run scripts/app.py
```

## Arborescence

```
config_agentique/
├── AGENTS.md                  ← manifeste (règles + pipeline)
├── README_AGENTIQUE.md        ← ce fichier
├── agents/                    ← définitions des agents (rôle, entrées/sorties, justification)
├── skills/                    ← savoir-faire réutilisables, chacun adossé à un script
└── scripts/                   ← scripts intermédiaires (le vrai travail est fait ici)
    ├── config.py              ← constantes (racine surchargeable via DM1_AGENTIQUE_ROOT)
    ├── orchestrateur.py       ← pilote la chaîne de bout en bout
    ├── scrape_site.py         ← téléchargement pages + images avec cache disque
    ├── extraire_fiches.py     ← HTML locaux → DataFrame → pokemon.csv
    ├── couleurs.py            ← images → couleurs principales → couleurs.json
    ├── visualiser.py          ← DataFrame → figures matplotlib/seaborn (dont palettes.png)
    ├── exporter.py            ← validation + export CSV/JSON contraints
    └── app.py                 ← interface streamlit (point d'entrée utilisateur)
```

## Contrats communs

1. Respect du site : 2 secondes minimum entre deux requêtes (robots.txt de pokemondb.net).
2. Cache disque obligatoire : jamais deux fois la même requête réseau pour la même ressource.
3. Formats contraints en sortie : CSV (8 colonnes fixes), JSON (palettes), PNG (figures).
4. Jamais de `plt.show()` dans les scripts : les fonctions de visualisation renvoient `fig`.

## Racine des sorties

Par défaut, toutes les sorties (`Images_pages/`, `donnees/`, `exports/`) sont écrites dans
`config_agentique/`. Pour isoler un run dans un autre dossier (ex. des résultats de test) :

```bash
DM1_AGENTIQUE_ROOT=/chemin/vers/resultats python scripts/orchestrateur.py <url> <n>
```
