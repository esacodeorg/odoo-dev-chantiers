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

Chaque vidéo a son étiquette Git : `git checkout video-05` affiche le code tel qu'à la fin de la vidéo 5.

| N° | Vidéo | Guide | Code |
|---|---|---|---|
| **Partie 1** | **Les bases** | | |
| 00 | Bienvenue : créer sa propre application dans Odoo 20 | — | — |
| 01 | Comment fonctionne Odoo ? (3 minutes) | — | — |
| 02 | Installer Odoo 20 avec Docker | [docs/02](docs/02-installer-odoo-docker.md) | `video-02` |
| 03 | Ta première base : données de démonstration, applications, modules réutilisables | [docs/03](docs/03-premiere-base.md) | — |
| 04 | Le mode développeur et le code source d'Odoo | [docs/04](docs/04-mode-developpeur-et-code-source.md) | — |
| **Partie 2** | **Premier module** | | |
| 05 | Manifeste et premier modèle | [docs/05](docs/05-premier-module.md) | `video-05` |
| 06 | Droits d'accès, vues liste et formulaire (onglets, `required` / `readonly` / `invisible`), menu | [docs/06](docs/06-droits-vues-menu.md) | `video-06` |
| 07 | Les types de champs, champs liés (`related`) | [docs/07](docs/07-types-de-champs.md) | `video-07` |
| **Partie 3** | **Le modèle de données** | | |
| 08 | Relations : Many2one, One2many, Many2many ; suppression en cascade, restreinte ou vidée (`ondelete`) | [docs/08](docs/08-relations.md) | `video-08` |
| 09 | Traduire son module : le fichier `.pot`, puis `fr.po` | [docs/09](docs/09-traduction.md) | `video-09` |
| 10 | Champs calculés et stockés (`compute`, `@api.depends`, `store`), `onchange`, nom affiché (`display_name`) | [docs/10](docs/10-champs-calcules.md) | `video-10` |
| 11 | Contraintes (`models.Constraint`, `@api.constrains`), messages d'erreur (`UserError`, `ValidationError`, `@api.ondelete`), valeurs par défaut, séquences | [docs/11](docs/11-contraintes-sequences.md) | `video-11` |
| **Partie 4** | **Étendre Odoo sans le casser** | | |
| 12 | Héritage de modèles : `_inherit`, le piège du démarrage (mise à niveau en ligne de commande), surcharger `create` et `write` | [docs/12](docs/12-heritage-modeles.md) | `video-12` |
| 13 | Héritage de vues : bouton intelligent, onglet, colonne, attributs, sous-liste, vues héritées et xpath introuvable | [docs/13](docs/13-heritage-vues.md) | `video-13` |
| 14 | Le chatter : suivi des modifications (`tracking`), activités planifiées par le code, notes avec `message_post` | [docs/14](docs/14-chatter.md) | `video-14` |
| **Partie 5** | **L'interface** | | |
| 15 | Recherche : vue de recherche sur plusieurs champs (`filter_domain`), filtres et regroupements, panneau de recherche, filtre par défaut | [docs/15](docs/15-recherche.md) | `video-15` |
| 16 | Vues kanban (colonnes par état), calendrier, pivot et graphique | [docs/16](docs/16-vues-kanban-calendrier-pivot-graphique.md) | `video-16` |
| 17 | Bouton intelligent, widgets (priorité, pastilles), domaine et valeur par défaut | [docs/17](docs/17-bouton-intelligent-widgets-domaine.md) | `video-17` |
| **Partie 6** | **La logique métier** | | |
| 18 | Boutons d'action (démarrer, terminer, annuler avec confirmation), vérification dans la méthode | [docs/18](docs/18-boutons-statuts.md) | `video-18` |
| 19 | Assistants : TransientModel, fenêtre (target new), menu Actions, bouton type action, garde-fou et message | [docs/19](docs/19-assistants.md) | `video-19` |
| 20 | Actions serveur, tâches planifiées (`ir.cron`), règles d'automatisation et webhook | [docs/20](docs/20-automatiser.md) | `video-20` |
| **Partie 7** | **La sécurité** | | |
| 21 | Groupes, privilège et droits d'accès Odoo 20 (`ir.access` avec domaine), vérification avec un utilisateur | [docs/21](docs/21-groupes-droits.md) | `video-21` |
| 22 | Multi-société : restriction par société (`ir.access` sans groupe), `check_company`, vérification avec un utilisateur | [docs/22](docs/22-multi-societe.md) | `video-22` |
| **Partie 8** | **Les sorties** | | |
| 23 | Rapports PDF QWeb : action `ir.actions.report`, modèle avec `external_layout`, tableau des tâches, bouton Imprimer, `print_report_name`, logo de la société | [docs/23](docs/23-rapports-pdf.md) | `video-23` |
| 24 | Modèles d'e-mail et fichiers de données : `mail.template`, bouton Envoyer par e-mail (`mail.compose.message`), e-mail automatique (`message_post_with_source`), `noupdate` | [docs/24](docs/24-emails.md) | `video-24` |
| **Partie 9** | **Le web** | | |
| 25 | Contrôleurs HTTP et portail client : `http.route`, `CustomerPortal`, carte `portal.entry`, `portal.mixin`, fiche et PDF dans le portail | [docs/25](docs/25-portail.md) | `video-25` |
| 26 | L'API externe : les façons de parler à Odoo, JSON-2 (clé API, `/doc`, script Python, erreurs et droits), notre propre API (`/api/sites`, `type='json2'`, `auth='bearer'`), la tester avec Postman, Bruno ou REST Client, pourquoi MCP, serveur MCP et Claude | [docs/26](docs/26-api-externe.md) | `video-26`, `video-26-api`, `video-26-mcp` |
| **Partie 10** | **Le front-end** | | |
| 27 | OWL : premier composant : action client, `Component` et template, assets, `useService("orm")`, `formattedReadGroup`, `proxy`, `onWillStart`, `doAction`, couleurs et graphique (`useChart`, Chart.js) ; pièges OWL 2 → OWL 3 | [docs/27](docs/27-owl.md) | `video-27`, `video-27-4` |
| 28 | Widgets de champ : lire `badge` et `priority`, écrire le nôtre (`standardFieldProps`, registre `fields`, SCSS), le rendre modifiable (`record.update`, `props.readonly`) et lui donner une option (`extractProps`) | [docs/28](docs/28-widgets.md) | `video-28` |
| 29 | Le site web : page publique `/sites` (`website.layout`, `website.published.mixin`), menu et pied de page par héritage, bloc de construction (`t-snippet`), style SCSS (`web.assets_frontend`) | [docs/29](docs/29-site-web.md) | `video-29` |
| **Partie 11** | **Qualité et production** | | |
| 30 | Ranger le projet comme Odoo : conventions du module `sale`, un fichier de menus imbriqués, une vue par modèle, `__init__` et manifeste rangés par groupes | [docs/30](docs/30-ranger-le-projet.md) | `video-30` |
| 31 | Déboguer : les logs et `_logger`, lire un traceback, le mode développeur, `odoo shell` et `breakpoint()` | [docs/31](docs/31-deboguer.md) | `video-31` |
| 32 | Tests automatisés : premier test, un test qui échoue, lancer un seul test, les bonnes habitudes | [docs/32](docs/32-tests.md) | `video-32` |
| 33 | Performance : le profileur, `assertQueryCount`, le piège de la boucle et `_read_group`, `index=True`, créations en lot | [docs/33](docs/33-performance.md) | `video-33` |
| 34 | Migration : renommer un champ sans perdre ses données (script `pre`), corriger les données (script `post`), tester sur une copie neutralisée, `upgrade_code` et OpenUpgrade pour changer de version d'Odoo | [docs/34](docs/34-migration.md) | `video-34` |
| 35 | Git (`.gitignore`, branche par version, push), tests à chaque push avec GitHub Actions, réglages de production (`workers`, `list_db` et `dbfilter`, nginx), publication sur l'Odoo Apps Store | [docs/35](docs/35-git-tests-deploiement.md) | `video-35` |
| **Bonus** | | | |
| B1 | Installer Odoo 20 sans Docker : paquet `.deb` sur Ubuntu Desktop 24.04 (Centre d'applications, apt, dépôt), sources sur Ubuntu Server 26.04 (venv, `--http-interface`), installateur Windows (services, `odoo.conf`) | [docs/B1](docs/B1-installer-sans-docker.md) | — |
| B2 | Odoo 17, 18, 20 : ce qui a changé. Porter un module d'Odoo 17 : version du manifeste, `ir.access`, `list`, fin d'`attrs` ; pièges silencieux (`aggregator`, `models.Constraint`, `_compute_display_name`, `<chatter/>`) ; `upgrade_code`, `read_group`, OWL 3, dépréciations « Since 20.0 » | [docs/B2](docs/B2-odoo-17-18-20.md) | — |
| B3 | L'IA au service du développeur Odoo : le socle (contexte, avantages, bases, vigilance) ; installer VS Code, Claude Code et l'extension (Windows, Ubuntu, PATH) ; `CLAUDE.md`, une tâche précise, chaque diff relu, les tests ; un module complet de bout en bout (registre des incidents de cybersécurité) ; un commit par tâche, secrets protégés (`deny`), ta version, le mode Manual | [docs/B3](docs/B3-assistant-de-code.md) | — |

## Avant de développer

1. **Paramétrer** : Odoo le fait-il déjà ?
2. **Utiliser l'existant** : une application Odoo ou un module de l'[App Store](https://apps.odoo.com) (version 20.0) répond-il au besoin ?
3. **Développer** en dernier recours, dans un module séparé, sans jamais modifier le code d'Odoo.

## Licence

LGPL-3.0, comme Odoo Community.
