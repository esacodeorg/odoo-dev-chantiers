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

Chaque vidéo a son étiquette Git : `git checkout video-03` affiche le code tel qu'à la fin de la vidéo 3.

| N° | Vidéo | Code |
|---|---|---|
| 00 | Bienvenue dans la série | — |
| 01 | Comprendre Odoo en 3 minutes | — |
| 02 | Installer Odoo 20 avec Docker | `video-02` |
| 03 | Ton premier module | `video-03` |

## Licence

LGPL-3.0, comme Odoo Community.
