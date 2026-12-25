# 26 · L'API externe : JSON-2, notre propre API et MCP

Objectif : une autre application (site web, appli mobile, script, IA) lit, crée et modifie nos chantiers, sans passer par l'interface.

## 26-1 · Les façons de parler à Odoo

| API | Depuis | Points forts | Limites |
|---|---|---|---|
| XML-RPC (`/xmlrpc/2`) et JSON-RPC (`/jsonrpc`) | les débuts (OpenERP) | presque tous les langages | base, identifiant et mot de passe à chaque appel ; dépréciées depuis Odoo 19, service `db` retiré en Odoo 20, `common` et `object` supprimés en Odoo 22 (automne 2028) |
| JSON-2 (`/json/2/<modèle>/<méthode>`) | Odoo 19 | une clé API, du JSON simple | une transaction par appel ; sur Odoo Online, réservée au plan Custom (selon la documentation) |
| Notre propre API (contrôleur) | — | nos adresses, notre format, plusieurs étapes en une transaction | à coder et à maintenir |
| MCP | — | une IA découvre nos outils | à bien sécuriser |

Documentation officielle : [External RPC API](https://www.odoo.com/documentation/20.0/developer/reference/external_rpc_api.html), [External JSON-2 API](https://www.odoo.com/documentation/20.0/developer/reference/external_api.html). Les contrôleurs `@route(type='jsonrpc')` ne sont pas concernés par la dépréciation.

Référence dans Odoo : `rpc/controllers/json2.py` (la route `/json/2/<model>/<method>`).

## Ce qu'il faut installer : rien

| Module | Rôle | Installation |
|---|---|---|
| `rpc` (Points de terminaison RPC) | les adresses de l'API : `/json/2` et les anciennes `/xmlrpc`, `/jsonrpc` | automatique |
| `api_doc` (API Documentation) | la page `/doc` : modèles, champs, méthodes, exemples | automatique |

Notre modèle `construction.site` est accessible tout de suite : rien à coder dans le module.

## 26-2 · L'API JSON-2 et la clé API

- Une adresse par modèle et par méthode : `POST /json/2/construction.site/search_read`, avec les paramètres en JSON.
- `auth='bearer'` : on entre avec une clé API, dans l'en-tête `Authorization: bearer <clé>`.
- `get_public_method` : seules les méthodes publiques sont appelables (pas de `_` au début).
- La méthode s'exécute avec les droits de l'utilisateur de la clé.

Créer la clé : Mes préférences › Sécurité › **Create API Key** (mot de passe redemandé, nom, durée). La clé n'est affichée qu'une fois. **Create Read-only API Key** donne une clé en lecture seule.

`/doc` : choisir un modèle, filtrer par module, coller la clé (icône clé), puis **Run** sur une méthode.

## 26-3 · Un script Python

Voir [`scripts/sites_api.py`](../scripts/sites_api.py) : une fonction `call(model, method, **params)` basée sur `requests.post`.

- La clé est lue dans la variable d'environnement `ODOO_API_KEY`, jamais écrite dans le code.
- `X-Odoo-Database` : obligatoire quand le serveur a plusieurs bases.
- `search_read` (`domain`, `fields`), `create` (`vals_list`), `write` (`ids`, `vals`).

L'API passe par l'ORM : notre `create` (référence, activité) et le suivi du chatter s'appliquent comme depuis l'interface.

**Piège :** sans `context` contenant `lang`, les textes créés par Odoo sont en anglais (« Plan the site visit »).

## 26-4 · Nos méthodes, les erreurs et les droits

- Nos méthodes publiques s'appellent pareil : `action_start` avec `ids=[...]`.
- `context={"lang": "fr_FR"}` : messages et textes en français.
- En cas d'erreur, Odoo renvoie un JSON avec `message` : 422 (`UserError`, par exemple « Impossible de supprimer un chantier déjà démarré. »), 403 (méthode privée, droits), 401 (clé invalide).
- La clé d'un utilisateur du portail ne voit que les chantiers de son entreprise (vidéo 25).

XML-RPC et JSON-RPC (`/xmlrpc/2`, `/jsonrpc`) : dépréciés depuis Odoo 19, suppression prévue en Odoo 22. Pour un nouveau projet : JSON-2.

## Bonnes pratiques

- Un utilisateur dédié à l'application, avec seulement les droits nécessaires.
- Une clé en lecture seule si l'application ne fait que lire.
- Une durée limitée.
- La clé dans une variable d'environnement, jamais dans le code ni sur Git.

## 26-5 · Notre propre API : lire

Pourquoi, alors que JSON-2 existe ? Avec JSON-2, l'autre application doit connaître l'intérieur d'Odoo (`construction.site`, `partner_id`, les domaines) : si on renomme un champ, son code casse. Notre API lui donne un contrat simple : `/api/sites`, avec des noms clairs (`customer`), et seulement ce qu'on veut montrer.

Voir [`controllers/api.py`](../addons/construction_site/controllers/api.py) :

- `type='json2'` : Odoo lit le corps en JSON et renvoie le résultat en JSON, erreurs comprises (avec leur code). Pas encore dans la documentation des contrôleurs, mais c'est le type de la route JSON-2 elle-même (`rpc/controllers/json2.py`, `odoo/http/dispatcher.py`).
- `auth='bearer'` + `bearer_scope='rpc'` : une clé API dans l'en-tête `Authorization` ; sans en-tête, la session du navigateur (quand on tape l'adresse soi-même). `bearer_scope` est obligatoire avec `bearer`.
- `_site_data` : notre format (`or None` : `null` plutôt que `false`).
- `NotFound` : erreur 404, avec un message traduisible (`request.env._`).

```
GET /api/sites        → la liste
GET /api/sites/1      → un chantier
GET /api/sites/999    → 404 « Chantier introuvable : 999 »
```

Sans session ni clé (fenêtre privée) : 401, Odoo demande une clé API. Pas de page de connexion : c'est une API.

```
curl.exe http://localhost:8069/api/sites/1 `
  -H "Authorization: bearer $env:ODOO_API_KEY" `
  -H "X-Odoo-Database: chantiers05"
```

Python modifié : redémarrer, puis mettre à niveau. Nouveau texte traduit : « Site not found ».

## 26-6 · Notre API : créer, et les erreurs

- `POST /api/sites` : les paramètres arrivent du corps JSON (`name`, `customer`, `start_date`).
- `BadRequest` (400) si le nom ou le client manque, `NotFound` (404) si le client est introuvable.
- `request.make_json_response(..., status=201)` : le code 201 « Created ».
- Chercher le client et créer le chantier : un seul appel, donc une seule transaction (avec JSON-2, il faudrait deux appels).
- Un JSON mal écrit : 400, sans une ligne de notre part (c'est le dispatcher `json2`).
- `request.env` porte les droits de l'utilisateur de la clé : la clé d'un client du portail ne voit que ses chantiers, et reçoit 403 sur les autres.

```
curl.exe -i -X POST http://localhost:8069/api/sites `
  -H "Authorization: bearer $env:ODOO_API_KEY" `
  -H "Content-Type: application/json" `
  -H "X-Odoo-Database: chantiers05" `
  -d "@scripts/new_site.json"
```

Voir [`scripts/new_site.json`](../scripts/new_site.json). Pour faire évoluer le contrat sans rien casser : une version dans l'adresse (`/api/v1/sites`).

Laquelle choisir ? JSON-2 pour nos propres scripts (tout le modèle, rien à coder) ; notre API pour un partenaire ou une application mobile (contrat simple et stable, plusieurs étapes en une transaction).

## 26-7 · Tester son API : Postman et les autres

curl est précis et parfait pour automatiser ; pour explorer une API, un client graphique est plus confortable (méthode, adresse, en-têtes et corps dans des onglets, réponse mise en forme).

**Postman** : importer les deux fichiers de [`scripts/postman/`](../scripts/postman/) (bouton **Import**) :

- `Chantiers API.postman_collection.json` : 4 requêtes (liste, chantier 1, création, erreur « client inconnu ») ;
- `Odoo local.postman_environment.json` : `base_url`, `db` et `api_key` (vide : y coller une clé de test, marquée comme sensible).

Choisir l'environnement **Odoo local** en haut à droite, puis **Send**. Les requêtes utilisent `{{base_url}}`, `{{db}}` et `{{api_key}}`.

La clé : la garder en valeur **locale** (elle reste sur le poste) ; une valeur **partagée** est synchronisée avec le cloud de Postman et visible par l'équipe. Jamais de clé de production.

Les autres, qui donneraient exactement la même chose (c'est Odoo qui répond) :

| Outil | Pour |
|---|---|
| curl | scripts, automatisation |
| [Postman](https://www.postman.com/) | le plus répandu, travail en équipe (avec un compte) |
| [Bruno](https://www.usebruno.com/) | open source, sans compte, collections en fichiers dans Git |
| [Insomnia](https://insomnia.rest/) | client graphique de Kong |
| [REST Client](https://marketplace.visualstudio.com/items?itemName=humao.rest-client) | rester dans VS Code : [`scripts/api.http`](../scripts/api.http), clic sur **Send Request** |

Pour REST Client, la clé est lue dans la variable d'environnement `ODOO_API_KEY` (`{{$processEnv ODOO_API_KEY}}`) : lancer VS Code depuis un terminal où elle est définie.

## 26-8 · Pourquoi MCP ?

- Une API est faite pour un développeur : il lit la documentation et écrit le code à l'avance. Une IA découvre sur le moment ce qu'elle peut faire : MCP (Model Context Protocol) lui donne une liste d'outils, chacun avec un nom, une description et ses paramètres. MCP ne remplace pas l'API : le serveur MCP l'utilise.
- Le client (l'IA) demande la liste des outils, choisit un outil, demande la permission, le serveur appelle Odoo avec la clé, l'IA répond. Standard ouvert lancé par Anthropic fin 2024 : le même serveur marche avec plusieurs clients.
- Odoo 20 Enterprise : un serveur MCP officiel dans l'application IA, à l'adresse `<base>/mcp`, avec une clé de type MCP ; les outils sont des actions serveur (case « Available in MCP »). Voir [AI MCP server](https://www.odoo.com/documentation/20.0/applications/productivity/ai/mcp_server.html). Non testé ici (licence Enterprise).
- Community : pas de serveur MCP fourni. L'Apps Store propose de nombreux modules MCP (souvent payants), en général généralistes : toute la base devient des outils, parfois jusqu'à supprimer ou appeler n'importe quelle méthode. Avant d'installer : l'éditeur, le code, et les droits de la clé.
- Généraliste pour explorer ou pour un administrateur ; spécialisé (quelques outils précis) pour une équipe ou un client. Toujours une clé avec peu de droits.

## 26-9 · Brancher une IA : le serveur MCP

MCP (Model Context Protocol) : la prise standard entre une IA et nos programmes. L'IA parle à un serveur MCP (notre code), qui appelle l'API JSON-2 avec la clé.

L'IA n'entre jamais dans Odoo : elle n'a que les outils qu'on lui donne, avec les droits de la clé.

La logique, côté code :

1. L'application d'IA (le client) lance notre script et lui parle par l'entrée et la sortie standard (stdio).
2. `tools/list` : le serveur renvoie, pour chaque outil, son nom, sa description et ses paramètres, tirés de la fonction Python (nom, docstring, annotations de type).
3. `tools/call` : l'IA choisit un outil et envoie les arguments ; notre fonction s'exécute, appelle Odoo par JSON-2 et renvoie le résultat en JSON.

Trois morceaux dans le code : `mcp = MCPServer(...)`, `@mcp.tool()` sur chaque fonction, `mcp.run()`.

Le serveur est un script externe (`scripts/`), pas une partie du module : Odoo ne change pas, le script lui parle par l'API avec une clé. Au besoin, on peut en faire un module Odoo qui expose MCP en HTTP, comme le font plusieurs modules de l'Apps Store.

Voir [`scripts/mcp_chantiers.py`](../scripts/mcp_chantiers.py) :

- `pip install mcp` : en version 2, `FastMCP` s'appelle `MCPServer` (`from mcp.server.mcpserver import MCPServer`).
- On reprend la fonction `call` ; en cas d'erreur, on lève une exception avec le message d'Odoo, que l'IA peut lire.
- Un outil = une fonction Python avec `@mcp.tool()` : `list_sites`, `create_site`, `start_site`. Pas d'outil de suppression.
- L'IA choisit un outil avec son nom, sa description (la docstring) et le type de ses paramètres : descriptions courtes et claires.

Tester sans IA avec l'inspecteur officiel (Node.js 22) :

```
npx @modelcontextprotocol/inspector -e ODOO_API_KEY=$env:ODOO_API_KEY python scripts/mcp_chantiers.py
```

Connexion, onglet **Tools**, choisir un outil, **Execute Tool** : la liste des résultats s'affiche dans **Results**.

## 26-10 · Parler à Odoo en français

Le fichier [`.mcp.json`](../.mcp.json) à la racine du projet déclare le serveur `chantiers`. La clé n'y est pas écrite : `${ODOO_API_KEY}` est lue dans la variable d'environnement.

```
claude -p "Quels chantiers sont en cours ?" --mcp-config .mcp.json `
  --allowedTools mcp__chantiers__list_sites
```

- Claude choisit l'outil, Odoo répond, Claude met en forme.
- `--allowedTools` : on autorise les outils un par un (dans une session interactive, Claude demande la permission).
- Une demande sans outil correspondant (« supprime le chantier… ») est refusée : pas d'outil, pas d'action. Et Odoo vérifie toujours les droits de la clé et nos règles.
- Grâce au `context` `lang` de `call`, les textes créés (activité « Planifier la visite du chantier ») sont en français.

Bonnes pratiques pour une IA branchée à Odoo : un utilisateur dédié, une clé en lecture seule pour un assistant qui consulte, peu d'outils précis (jamais un outil qui appelle n'importe quelle méthode), et les outils autorisés un par un.

Module inchangé : rien à traduire.
