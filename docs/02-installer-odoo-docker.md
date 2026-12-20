# 02 · Installer Odoo 20 avec Docker

## Pourquoi Docker ?

- **Rapide** : Odoo et sa base de données démarrent en une commande, sans installer Python ni PostgreSQL à la main.
- **Identique partout** : même version, mêmes dépendances sur Windows, macOS et Linux. Ce qui marche chez toi marche chez les autres.
- **Propre** : tout vit dans des conteneurs. On supprime, on recommence, l'ordinateur reste intact.
- **Proche de la production** : les serveurs Odoo tournent souvent avec Docker.

Vocabulaire :

| Mot | En clair |
|---|---|
| Image | le modèle prêt à l'emploi (`odoo:20`, `postgres:17`) |
| Conteneur | une image qui tourne |
| Volume | un dossier qui survit aux conteneurs (la base, les fichiers) |
| `docker-compose.yml` | la recette : quels conteneurs, quels ports, quels dossiers |

## Prérequis

Docker fonctionne sous **Windows, macOS et Linux**.

- Système 64 bits, virtualisation activée (BIOS / UEFI), 8 Go de mémoire conseillés.
- **Windows** : Docker Desktop s'appuie sur WSL 2 ; accepter son installation et redémarrer si demandé.
- **Linux** : Docker Engine et le plugin Compose suffisent.
- Détails à jour : [documentation officielle de Docker](https://docs.docker.com/get-started/get-docker/).

## Installer

1. Installer [Docker Desktop](https://www.docker.com/products/docker-desktop/) (ou Docker Engine sous Linux) et [Git](https://git-scm.com/), puis **lancer Docker** avant d'ouvrir le terminal.
2. Récupérer le projet et démarrer :

```bash
git clone https://github.com/esacodeorg/odoo-dev-chantiers.git
cd odoo-dev-chantiers
docker compose up -d
docker compose ps
```

3. Patienter quelques secondes, ouvrir http://localhost:8069 et créer une base. Odoo propose un **mot de passe maître** : le noter, il protège la gestion des bases. Cocher « Demo Data » pour s'entraîner.

> Odoo **Community** : certaines applications vues ailleurs (Studio, comptabilité complète…) sont réservées à Enterprise. Elles n'apparaîtront pas ici, c'est normal.

## Au quotidien

| Commande | Rôle |
|---|---|
| `docker compose up -d` | démarrer |
| `docker compose logs -f odoo` | lire le journal (les erreurs s'y affichent) |
| `docker compose restart odoo` | redémarrer Odoo |
| `docker compose stop` | arrêter sans rien perdre |
| `docker compose down -v` | tout effacer, **base comprise** |

## Problèmes fréquents

- **Port 8069 déjà utilisé** : copier `.env.example` en `.env` et changer `ODOO_PORT`.
- **Page qui ne s'affiche pas** : attendre quelques secondes, puis `docker compose logs -f odoo`.
- **Journal « HTTP service running on 127.0.0.1:8069 » mais page qui ne charge pas** : Odoo 20 écoute par défaut sur 127.0.0.1. Garder `http_interface = 0.0.0.0` dans `config/odoo.conf`.
