## Pipeline global

```
URL du site ──► [Scraper] ──► pages HTML + images (cache disque)
                    │
                    ▼
              [Extracteur] ──► pokemon.csv (schéma fixe, 8 colonnes)
                    │
                    ▼
              [AnalysteCouleurs] ──► palettes RGB par Pokémon (couleurs.csv)
                    │
                    ▼
              [Visualiseur] ──► figures + app streamlit interactive
                    │
                    ▼
              [Exporteur] ──► exports validés (CSV / JSON contraints)
```

L'Orchestrateur pilote la chaîne de bout en bout, de l'URL d'entrée jusqu'aux fichiers
exportés, en appelant les sous-agents dans l'ordre.

## Arborescence

```
agentique/
├── AGENTS.md                  ← ce manifeste (règles + pipeline)
├── README_AGENTIQUE.md        ← description détaillée pour le rendu du DM
├── agents/                    ← définitions des agents (rôle, entrées/sorties, justification)
│   ├── orchestrateur.md
│   ├── scraper.md
│   ├── extracteur.md
│   ├── analyste-couleurs.md
│   ├── visualiseur.md
│   └── exporteur.md
├── skills/                    ← savoir-faire réutilisables, chacun adossé à un script
│   ├── scraping-respectueux.md
│   ├── parsing-html.md
│   ├── palette-couleurs.md
│   ├── dataviz-seaborn.md
│   └── export-contraignant.md
└── scripts/                   ← scripts intermédiaires (le vrai travail est fait ici)
    ├── config.py              ← constantes : URL, User-Agent, délai robots.txt, dossiers
    ├── orchestrateur.py       ← pilote la chaîne de bout en bout (scraper → exporteur)
    ├── scrape_site.py         ← téléchargement pages + images avec cache disque
    ├── extraire_fiches.py     ← HTML locaux → DataFrame → pokemon.csv
    ├── couleurs.py            ← images → couleurs principales → couleurs.csv
    ├── visualiser.py          ← DataFrame → figures matplotlib/seaborn
    ├── exporter.py            ← validation + export CSV/JSON contraints
    └── app.py                 ← interface streamlit (point d'entrée utilisateur)
```

## Contrats communs (imposés à tous les agents)

1. Respect du site : 2 secondes minimum entre deux requêtes (robots.txt de pokemondb.net).
2. Cache disque obligatoire : jamais deux fois la même requête réseau pour la même ressource.
3. Formats contraints en sortie : CSV avec schéma fixe pour les données, JSON pour les palettes,
   PNG pour les figures. Aucune sortie libre.
4. Jamais de `plt.show()` dans les scripts : les fonctions de visualisation renvoient `fig`.