**Agentique** 

## 1. Vue d'ensemble

L'application construite est une interface **streamlit** (`scripts/app.py`) qui :

- **prend le site en entrée** (URL, nombre de Pokémon souhaité) et le scrape ;
- **produit une visualisation interactive** des éléments scrapés (types, générations,
  régression poids/taille, palettes de couleurs, heatmaps) ;
- **permet de sauvegarder les informations dans des formats contraints** (CSV à schéma fixe,
  JSON pour les palettes, PNG pour les figures) — rien ne part en vrille.

Les éléments repris du DM : `requests` + `User-Agent` et délai
robots.txt, `BeautifulSoup` pour le parsing, `pandas`/`numpy` (cours 4),
`PIL`/`matplotlib`/`seaborn` et le pattern `fig, ax = plt.subplots(...) ; return fig` (cours 5).

## 2. Les agents et leur justification

| Agent | Rôle | Justification |
|---|---|---|
| **Orchestrateur** (`agents/orchestrateur.md`) | Pilote la chaîne complète : URL → scrape → extraction → couleurs → visu → export. | Un point d'entrée unique évite à l'utilisateur de coordonner 5 outils à la main ; il garantit l'ordre des étapes et la cohérence des fichiers produits. |

| **Scraper** (`agents/scraper.md`) | Télécharge pages HTML et images avec cache disque et délai de 2 s. |

| **Extracteur** (`agents/extracteur.md`) | Transforme les HTML locaux en DataFrame structuré (8 colonnes fixes). | Séparer « télécharger » et « comprendre » : le parsing BeautifulSoup est testable hors-ligne sur le cache, et produit un format unique consommé par tous les agents suivants. |

| **AnalysteCouleurs** (`agents/analyste-couleurs.md`) | Calcule les 3 couleurs principales de chaque image (quantification PIL). | Traitement d'image coûteux et reproductible : un agent dédié garantit que la méthode des couleurs (k-means via `quantize`) est appliquée identiquement à toutes les images. |

| **Visualiseur** (`agents/visualiseur.md`) | Produit les figures (types, générations, régression, heatmaps, palettes) et l'app streamlit interactive. | Regroupe tout ce qui touche à l'affichage ; c'est lui qui expose les graphiques en français, interactifs, dans l'interface. |

| **Exporteur** (`agents/exporteur.md`) | Valide puis sauvegarde les résultats en CSV/JSON/PNG contraints. | Vérifie le schéma avant toute écriture, pour que les sauvegardes restent dans des formats stricts. |

## 3. Les skills et leur justification

| Skill | Contenu | Justification |
|---|---|---|
| `skills/scraping-respectueux.md` | Règles réseau : User-Agent, `time.sleep(2)`, `timeout`, `stream=True`, cache disque. | Encapsule le cours 6 dans un skill réutilisable par tout agent qui touche au réseau. |
| `skills/parsing-html.md` | Extraction ciblée : `<main>`, `vitals-table`, regex génération, `<p>` directs. | Le parsing est la compétence centrale; un skill évite de réexpliquer BeautifulSoup à chaque agent. |
| `skills/palette-couleurs.md` | Méthode `couleurs_principales` (quantize, filtrage du fond blanc, écart de distance). | Documente la fonction fournie du DM (ex. 11) et ses paramètres, pour que l'analyste l'applique correctement. |
| `skills/dataviz-seaborn.md` | Patterns de figures : `return fig`, titres en français, regplot, heatmap, explode des doubles types. | Garantit la cohérence visuelle de toutes les sorties (cours 5 + seaborn). |
| `skills/export-contraignant.md` | Schémas imposés : `pokemon.csv` (8 colonnes), `couleurs.json`, PNG. Validation avant écriture. | C'est le skill qui matérialise la consigne « formats contraints (CSV etc.), ne le laissez pas partir en vrille ». |

## 4. Les scripts intermédiaires (obligatoires)

Chaque étape est un script CLI exécutable
indépendamment (`python scripts/<script>.py ...`) ; les agents ne font qu'orchestrer :

- `scripts/config.py` — constantes partagées (URL, UA, délai, chemins).
- `scripts/scrape_site.py` — `python scrape_site.py <url> <n>` → `Images_pages/` + `donnees/images/`.
- `scripts/extraire_fiches.py` — `python extraire_fiches.py` → `donnees/pokemon.csv`.
- `scripts/couleurs.py` — `python couleurs.py` → `donnees/couleurs.json`.
- `scripts/visualiser.py` — `python visualiser.py` → `donnees/figures/*.png`.
- `scripts/exporter.py` — `python exporter.py <src> <dest> --format csv|json` → export validé.
- `scripts/app.py` — `streamlit run scripts/app.py` → interface interactive complète.

## 5. Flux de données

```
URL + n ──► Images_pages/*.html ──► donnees/pokemon.csv ──► donnees/couleurs.json
                │                        │                        │
                └──► donnees/images/*.png ──┘                        ▼
                                       app streamlit ◄── donnees/figures/*.png
                                              │
                                              ▼
                                    exports validés (CSV/JSON/PNG)
```

## 6. Lancement

```bash
cd agentique
python scripts/scrape_site.py https://pokemondb.net/pokedex/all 60
python scripts/extraire_fiches.py
python scripts/couleurs.py
python scripts/visualiser.py
streamlit run scripts/app.py
```

##Problèmes rencontrés##

Exercice 6: utiliser "im = Image.open(r.raw)" me causais des erreur BytesIO dans l'exercice 9 au moment de la réutiliser. J'ai essayé d'installer des packages, de me faire expliquer le code par une IA, de le faire directement rédiger par ue IA mais ça n'a pas résolu le problème. J'ai donc remplacé r.raw par chemin, ce qui fonctionne également. En revanche, cela fonctionne également sans stream = True.

Exercice 10: malgré de nombreuses tentatives d'introduire une boucle permettant de vérifier si les pokémon.html sont déjà téléchargés, je n'ai pas réussi. J'ai essayé de la glisser dans les fonctions, construire_df, puis dans extraire_fiche, et ainsi de suite puisque chacune de ces fonctions appelle une des précédentes. Finalement J'ai quand même rédigé la fonction au-dessus de l'exercice 2.

**Déclaration usage IA**

*Utilisation de vibe en local pour la création des sous-agents et des fichiers skills.*

prompt: "Tu as dans ce dossier accès au fichier dm1, d'exercices python de webscrapping et de parsing. Crée un sous-agent lecteur pour le lire et te faire un rapport. Une fois celui ci obtenu, crée la structure agentique (Agent.md, sous-agents, fichiers skills) permettant d'automatiser par IA les tâches suivantes:

- webscrapping d'un site
- parsing du code html pour tirer certaines informations
- téléchargement des fiches pokémon et des images
- visualisation et traitement colorimétrique des images, création de Dataframe à partir des informations sur les pokémon

Ne modifie aucun des documents déjà existants dans ce dossier, tu as seulement le droit de créer les fichiers liés à l'agentique."


*lancement de la structure agentique*

prompt: "
────────────────────────────────────────────────────────────── Mistral Large 4[medium] · accept edits ─
> tu as accès dans ce dossier à une structure agentique, fait la tourner en suivant les indications présentes dans AGENTS.md, crée l'ensembles des sous-agents, utilise les skills. Suit ce qui est renseigné et seulement ce qui est renseigné, ne modifie, ne supprime aucun fichier déjà existant, ne sors pas du dossier config_agentique. Met tous les résultats dans un dossier que tu créera en parralèle, nommé resultats_agentique. Une fois toutes les tâches effectuées, propose moi un report mentionnant les données manquantes ou superflues de la structure agentique et le cas échéant des propositions pour l'améliorer. 
────────────────────────────────────────────────────────────────────────────────
~/Documents/Master 1/Chartes/Python/DM1/agentique/config_agentique ⧉                                                                               usage ▏      0% · ctx        0/400k"


*amélioration de la structure*

Comme l'indique le prompt précédent, j'ai demandé à Vibe de me proposer un rapport sur les améliorations possibles de la structure agentique. Voici un tableau des amléiorations que j'ai ensuite fait appliquer.

                                                                                                                                                                                                                
  ┌──────────────────────────────────────┬──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐   
  │ Fichier                              │ Changement                                                                                                                                                       │   
  ├──────────────────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤   
  │ scripts/config.py                    │ Racine des sorties paramétrable via DM1_AGENTIQUE_ROOT, défaut = config_agentique (les sorties ne sortent plus du dossier)                                       │   
  ├──────────────────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤   
  │ scripts/extraire_fiches.py           │ Nom lu via <main><h1> (fix du KeyError: 'Name'), get_text(" ", strip=True) (texte lisible, regex de génération fonctionnelle), argument n optionnel pour ne      │   
  │                                      │ retenir que les n Pokémon choisis                                                                                                                                │   
  ├──────────────────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤   
  │ scripts/couleurs.py                  │ convert("RGB") après quantize (fix du TypeError), filtre du fond blanc corrigé (min(c) > fond exclu), clés JSON en minuscules                                    │   
  ├──────────────────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤   
  │ scripts/visualiser.py                │ Génère désormais palettes.png (planche illustrations + palettes, nom fixe exigé par le skill)                                                                    │   
  ├──────────────────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤   
  │ scripts/app.py                       │ exports/ ancré sur la racine du projet au lieu du répertoire courant                                                                                             │   
  ├──────────────────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤   
  │ scripts/orchestrateur.py             │ Nouveau : pilote Scraper → Extracteur → AnalysteCouleurs → Visualiseur → Exporteur avec vérifications entre chaque étape                                         │   
  ├──────────────────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤   
  │ README_AGENTIQUE.md                  │ Nouveau : description détaillée de la structure (présente dans l'arborescence d'AGENTS.md mais manquante)                                                        │   
  ├──────────────────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤   
  │ AGENTS.md                            │ Arborescence mise à jour avec orchestrateur.py                                                                                                                   │   
  ├──────────────────────────────────────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤   
  │ pyproject.toml (racine DM1, hors     │ streamlit>=1.68 ajouté aux dépendances                                                                                                                           │   
  │ config_agentique)                    │                                                                                                                                                                  │   
  └──────────────────────────────────────┴──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘   
                                                                                                                                                                                                                
                                                                                                                                                                                                                
  Preuve                                                                                                                                                                                                        
                                                                                                                                                                                                                
  python scripts/orchestrateur.py https://pokemondb.net/pokedex/all 60 (avec DM1_AGENTIQUE_ROOT=resultats_agentique, cache déjà amorcé donc zéro requête réseau) termine en code 0 : CSV 60×8, 0 NaN, 60/60    ▂
  images valides, couleurs.json 60 palettes en minuscules couvrant tout le CSV, 5 PNG dont palettes.png, exports CSV/JSON validés. Les 8 scripts passent py_compile.                                            
                                                                                                                                                                                                                
  Une note : le run de vérification a régénéré les résultats dans resultats_agentique/ avec les scripts corrigés — report.md y documente les propositions, maintenant implémentées.                             


☑ 9/9 · All todos complete                                                                                                                                                                        Cmd/Alt+\ plan
─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── Mistral Large 4[medium] · accept edits ─
>  


────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
 › Main conversation
   Generic (Scraper) [ready] · 8.58k tokens
   Generic (Extracteur) [ready] · 16.4k tokens
   Generic (Analyste Couleurs) [ready] · 13.1k tokens
   Generic (Visualiseur) [ready] · 8.08k tokens
   Generic (Exporteur) [ready] · 8.42k tokens
   5 subagents waiting
~/Documents/Master 1/Chartes/Python/DM1/agentique/config_agentique ⧉                                                                                                     usage ▏      0% · ctx █▎     86.1k/400k

