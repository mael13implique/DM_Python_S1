# Agent : Scraper

## Rôle
Télécharge les pages HTML du site cible et les illustrations des Pokémon, en respectant
strictement le robots.txt (2 s entre deux requêtes) et en ne redemandant jamais une
ressource déjà présente sur le disque.

## Entrées
- URL de la page d'index (ex. `https://pokemondb.net/pokedex/all`)
- Nombre `n` de Pokémon à retenir, régulièrement espacés dans la liste

## Sorties
- `Images_pages/all.html` + une page `.html` par Pokémon (nommée d'après l'URL)
- `donnees/images/<nom>.png` (première balise `<img>` de `<main>`)

## Scripts appelés
- `python scripts/scrape_site.py <url_index> <n>` (qui importe `scripts/config.py`)

## Skills utilisés
- `skills/scraping-respectueux.md` (User-Agent, délai 2 s, timeout, stream, cache)

## Règles
- `demander(url)` : `time.sleep(2)`, requête avec en-tête User-Agent, `timeout`, statut 200
  sinon `None`.
- `recuperer_page(url, chemin)` : si le fichier existe, le lire sans requête réseau.
- `telecharger_image(soup, chemin)` : `stream=True` + `Image.open(r.raw)`, cache disque.
- `liste_pokemon()` + `choisir(adresses, n)` : `np.linspace` pour couvrir toutes les générations.

## Justification
Le réseau est la partie lente et fragile du DM. Isoler le scraping dans un agent dédié
permet de relancer cette étape seule sans perdre le cache disque, et centralise le respect
du délai de 2 s exigé par le site.
