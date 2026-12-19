# odoo-dev-chantiers

Code de la série vidéo **« Développer sur Odoo 20 »** (Odoo 20 Community) par [esacode](https://www.esacode.org), partenaire Odoo.

Fil rouge : un module `construction_site` (gestion des chantiers) qui grandit vidéo après vidéo.

## Démarrer

Prérequis : [Docker Desktop](https://www.docker.com/products/docker-desktop/) (Windows, macOS) ou Docker Engine (Linux), et Git.

```bash
git clone https://github.com/esacodeorg/odoo-dev-chantiers.git
cd odoo-dev-chantiers
docker compose up -d
```

Ouvrir http://localhost:8069, créer une base, puis installer **Gestion des chantiers** depuis Applications.

| Commande | Rôle |
|---|---|
| `docker compose up -d` | démarrer Odoo et PostgreSQL |
| `docker compose logs -f odoo` | suivre le journal d'Odoo |
| `docker compose restart odoo` | redémarrer Odoo (après un changement de manifeste) |
| `docker compose stop` | arrêter, sans rien perdre |
| `docker compose down -v` | tout supprimer, **base de données comprise** |

Mettre à jour le module après une modification :

```bash
docker compose exec odoo odoo -d <ma_base> -u construction_site --stop-after-init --db_host=db --db_user=odoo --db_password=odoo
```

## Structure

```
addons/construction_site/   le module
config/odoo.conf            configuration d'Odoo (développement)
docker-compose.yml          Odoo 20 + PostgreSQL 17
```

## Vidéos

Chaque vidéo a son étiquette Git : `git checkout video-04` affiche le code tel qu'à la fin de la vidéo 4.

| N° | Vidéo | Guide | Code |
|---|---|---|---|
| 00 | Bienvenue : créer sa propre application dans Odoo 20 | — | — |
| 01 | Comment fonctionne Odoo ? (3 minutes) | — | — |
| 02 | Installer Odoo 20 avec Docker | [docs/02](docs/02-installer-odoo-docker.md) | `video-02` |
| 03 | Le mode développeur et le code source d'Odoo | [docs/03](docs/03-mode-developpeur-et-code-source.md) | — |
| 04 | Ton premier module : manifeste et modèle | [docs/04](docs/04-premier-module.md) | `video-04` |
| 05 | Afficher ton module : droits d'accès, vues et menu | — | — |
| 06 | Modèles et champs, données de démonstration | — | — |
| 07 | Relier ses données : Many2one et One2many | — | — |
| 08 | Champs calculés : le budget restant | — | — |
| 09 | Boutons et statuts | — | — |
| 10 | Contraintes : bloquer les erreurs de saisie | — | — |
| 11 | Recherche, filtres et regroupements | — | — |
| 12 | Étendre Odoo sans le casser : l'héritage | — | — |
| 13 | Rapport PDF avec QWeb | — | — |
| 14 | Traduire son module (i18n) | — | — |
| 15 | Bonus : lire une erreur Odoo sans paniquer | — | — |
| 16 | Bonus : tests automatisés et Git | — | — |
| 17 | Bonus : Odoo 17, 18, 20, ce qui a changé | — | — |
| 18 | Bonus : l'IA au service du développeur Odoo | — | — |

## Avant de développer

1. **Paramétrer** : Odoo le fait-il déjà ?
2. **Utiliser l'existant** : une application Odoo ou un module de l'[App Store](https://apps.odoo.com) (version 20.0) répond-il au besoin ?
3. **Développer** en dernier recours, dans un module séparé, sans jamais modifier le code d'Odoo.

## Licence

LGPL-3.0, comme Odoo Community.
