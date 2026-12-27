# 35 · Git, tests automatiques, déploiement, Apps Store

Objectif : versionner le module, lancer ses tests à chaque push, préparer un serveur de production et publier le module sur l'Odoo Apps Store.

## 35-1 · Ton module dans Git

- Odoo lui-même est sur GitHub, avec une branche par version : `16.0`, `17.0`, `18.0`, `19.0`, `20.0`, et `master` pour la version en cours de développement (`git ls-remote --heads https://github.com/odoo/odoo`).
- Avant le premier commit, un fichier `.gitignore` :
  - `.env`, qui contient le mot de passe de la base : un secret ne va jamais sur GitHub, même dans un dépôt privé ;
  - `__pycache__/` et `*.pyc`, générés par Python.
- Le dépôt garde seulement `.env.example`, avec des valeurs d'exemple.
- Premier commit :

```
git init
git status
git add .
git commit -m "Construction Sites 20.0.1.30.0"
```

- Sans terminal : dans VS Code, la vue Contrôle de code source (l'icône des branches, à gauche). On écrit le message, puis on clique sur Valider.
- Une branche par version d'Odoo et un tag par version publiée, avec le numéro du manifeste :

```
git branch -M 20.0
git tag 20.0.1.30.0
git remote add origin https://github.com/<compte>/<depot>.git
git push -u origin 20.0
```

## 35-2 · Tester à chaque push et déployer

- `.github/workflows/tests.yml` : GitHub Actions lance les tests à chaque push et à chaque pull request.
  - Le travail tourne dans l'image `odoo:20`, avec un service `postgres:17`.
  - Une seule étape : `odoo -i construction_site --test-tags /construction_site --stop-after-init`.
- Quand un test échoue, Odoo renvoie un code de sortie non nul (`server.py`, `preload_registries`) et GitHub marque l'exécution en échec.
- Production (`config/odoo-prod.conf`, à copier en `odoo.conf` sur le serveur), d'après la documentation officielle (`administration/on_premise/deploy`) :
  - `workers` : règle de base (nombre de processeurs × 2) + 1 ; un worker sert environ 6 utilisateurs en même temps ; vérifier la mémoire ;
  - `proxy_mode = True` seulement derrière un proxy de confiance ;
  - `admin_passwd` long et tiré au hasard ;
  - `list_db = False` coupe le gestionnaire de bases **et** le sélecteur : sans `dbfilter`, la connexion devient impossible. Régler `dbfilter` d'abord (ex. `^chantiers05$`).
- nginx devant Odoo : le port 80 redirige vers HTTPS, `/websocket` va vers le port 8072, le reste vers 8069. Il faut un certificat SSL valide ; il en existe de gratuits.
- Mettre à jour le serveur : sauvegarde de la base et du filestore, `git pull`, mise à niveau du module (`-u construction_site`), redémarrage. Tester d'abord sur une copie (vidéo 34).

## 35-3 · Publier sur l'Odoo Apps Store

- apps.odoo.com : plus de 130 000 applications, à filtrer par version d'Odoo. Chercher là avant de développer.
- Manifeste : `name` (25 caractères au plus), `version` (commence par celle d'Odoo), `license`, `depends`.
  - Sans `license`, Odoo prend LGPL-3 avec un avertissement ; le store, lui, considère le module comme propriétaire.
  - `website` : l'adresse de l'auteur. Pour vendre : `price` (9 € minimum) et `currency` (`EUR` ou `USD`).
  - Le store conseille LGPL-3 pour un module libre, OPL-1 pour un module propriétaire.
- Page de présentation : `static/description/icon.png` et `index.html`, en anglais, sans JavaScript, images png, gif ou jpeg. Odoo l'affiche déjà dans Applications, sur la fiche du module.
- Soumission (avec un compte Odoo) : enregistrer l'adresse SSH du dépôt avec la branche après le dièse, par exemple `ssh://git@github.com/esacodeorg/odoo-dev-chantiers#20.0`. Dépôt privé : donner l'accès à l'utilisateur GitHub `online-odoo`.
- Vente : 70 % pour l'auteur ; prix le plus bas du web, ou le même ; pas de copie d'un module Enterprise ; les modules vendus ne marchent pas sur Odoo Online, sauf les modules de données.
- Nouvelle version d'Odoo : une nouvelle branche, la version du manifeste qui suit, `upgrade_code` et les tests, puis enregistrer la branche sur le store. Garder le même nom de module.
