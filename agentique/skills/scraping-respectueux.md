# Skill : scraping-respectueux

Savoir-faire réseau hérité du cours 6, encapsulé pour tout agent qui touche au web.

## Quand l'utiliser
Dès qu'une requête HTTP est nécessaire (Scraper, ou tout agent relançant un téléchargement).

## Règles
- En-tête `User-Agent` obligatoire sur chaque requête.
- `time.sleep(2)` avant chaque requête vers pokemondb.net (robots.txt).
- `timeout` systématique ; statut 200 attendu, sinon renvoyer `None` avec un message.
- `stream=True` pour les images, `Image.open(r.raw)` pour les lire.
- **Cache disque** : si le fichier local existe, le lire et ne JAMAIS re-requêter le site.

## Contrat
- Entrée : `url` (+ `chemin` de cache).
- Sortie : texte HTML de la page, ou contenu binaire de l'image, ou `None`.

## Script associé
`scripts/scrape_site.py` (fonctions `demander`, `recuperer_page`, `telecharger_image`,
`liste_pokemon`, `choisir` du DM).
