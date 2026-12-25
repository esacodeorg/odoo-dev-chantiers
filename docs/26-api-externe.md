# 26 · L'API externe (JSON-2)

Objectif : une autre application (site web, appli mobile, script) lit, crée et modifie nos chantiers, sans passer par l'interface.

Référence dans Odoo : `rpc/controllers/json2.py` (la route `/json/2/<model>/<method>`).

## Ce qu'il faut installer : rien

| Module | Rôle | Installation |
|---|---|---|
| `rpc` (Points de terminaison RPC) | les adresses de l'API : `/json/2` et les anciennes `/xmlrpc`, `/jsonrpc` | automatique |
| `api_doc` (API Documentation) | la page `/doc` : modèles, champs, méthodes, exemples | automatique |

Notre modèle `construction.site` est accessible tout de suite : rien à coder dans le module.

## 26-1 · L'API JSON-2 et la clé API

- Une adresse par modèle et par méthode : `POST /json/2/construction.site/search_read`, avec les paramètres en JSON.
- `auth='bearer'` : on entre avec une clé API, dans l'en-tête `Authorization: bearer <clé>`.
- `get_public_method` : seules les méthodes publiques sont appelables (pas de `_` au début).
- La méthode s'exécute avec les droits de l'utilisateur de la clé.

Créer la clé : Mes préférences › Sécurité › **Create API Key** (mot de passe redemandé, nom, durée). La clé n'est affichée qu'une fois. **Create Read-only API Key** donne une clé en lecture seule.

`/doc` : choisir un modèle, filtrer par module, coller la clé (icône clé), puis **Run** sur une méthode.

## 26-2 · Un script Python

Voir [`scripts/sites_api.py`](../scripts/sites_api.py) : une fonction `call(model, method, **params)` basée sur `requests.post`.

- La clé est lue dans la variable d'environnement `ODOO_API_KEY`, jamais écrite dans le code.
- `X-Odoo-Database` : obligatoire quand le serveur a plusieurs bases.
- `search_read` (`domain`, `fields`), `create` (`vals_list`), `write` (`ids`, `vals`).

L'API passe par l'ORM : notre `create` (référence, activité) et le suivi du chatter s'appliquent comme depuis l'interface.

**Piège :** sans `context` contenant `lang`, les textes créés par Odoo sont en anglais (« Plan the site visit »).

## 26-3 · Nos méthodes, les erreurs et les droits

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

Module inchangé : rien à traduire.
