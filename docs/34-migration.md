# 34 · La migration

Objectif : faire évoluer un module installé chez un client sans perdre ses données, puis savoir passer d'une version d'Odoo à la suivante.

## 34-1 · Renommer un champ sans perdre les données

- À chaque mise à niveau, Odoo compare la version du manifeste (sur le disque) à celle enregistrée dans la base. Applications › fiche du module : « Dernière version » = celle du manifeste.
- Renommer un champ stocké sans script (`surface` → `area`) : Odoo crée une colonne `area` vide et **supprime** l'ancienne colonne, avec ses valeurs. Les superficies sont perdues.
- Les scripts de migration (`odoo/modules/migration.py`) : un dossier `migrations/<version>/`, des fichiers `pre-*.py`, `post-*.py` ou `end-*.py`, chacun avec une fonction `migrate(cr, version)`.
  - `pre` : avant le chargement du module ;
  - `post` : juste après ;
  - `end` : quand tous les modules sont à jour.
- `migrations/20.0.1.30.0/pre-rename_surface.py` renomme la colonne avec `odoo.tools.sql` (`column_exists`, `rename_column`), puis la version du manifeste passe à `20.0.1.30.0`.
- Penser aussi aux traductions : la référence `field_construction_site__surface` devient `field_construction_site__area` dans le `.pot` et le `fr.po`.
- Le script ne tourne que si la version installée est plus ancienne que celle du dossier : il ne se relance pas à la mise à niveau suivante.

## 34-2 · Corriger les données et tester sur une copie

- Un script `post` dispose de l'ORM : `env = api.Environment(cr, SUPERUSER_ID, {})`, comme `l10n_sa/migrations/2.3/post-migrate.py`.
- `post-fill_reference.py` donne une référence (séquence `construction.site`) aux chantiers créés avant la séquence.
- Toujours tester sur une copie fraîche et neutralisée de la vraie base. La neutralisation désactive les serveurs d'e-mail et les actions planifiées de la copie.
  - Voie graphique : `/web/database/manager` › Duplicate, nouveau nom, case Neutralize, mot de passe maître.
  - Voie terminal :

```
docker compose exec odoo sh -c 'odoo db --db_host "$HOST" -r "$USER" -w "$PASSWORD" duplicate -f -n <base> <copie>'
```

- Dans le journal : `Running upgrade [>20.0.1.30.0] pre-rename_surface`, puis `Running upgrade [20.0.1.30.0>] post-fill_reference`.
- Sur un vrai serveur, le gestionnaire de bases doit être protégé par un mot de passe maître solide.
- Une fois la copie validée : sauvegarde (bouton Backup), puis la même mise à niveau sur la vraie base.
- Le dossier spécial `0.0.0` est lancé à chaque changement de version.

## 34-3 · Passer à une nouvelle version d'Odoo

- Le code suit la nouvelle version : préfixe de version du manifeste (`20.0.…`), changements d'API. Quelques exemples :
  - Odoo 17 : `attrs` et `states` refusés dans les vues (`ir_ui_view.py`) ;
  - Odoo 18 : `tree` → `list` ;
  - Odoo 20 : `get_param` → `get_str`.
- `upgrade_code` réécrit le code avec les scripts de `odoo/upgrade_code`. D'après sa propre description, c'est un coup de main, pas une solution miracle. Le lancer directement sur un seul module :

```
docker compose exec odoo python3 /usr/lib/python3/dist-packages/odoo/cli/upgrade_code.py --addons-path <dossier_du_module> --script tree-to-list
```

  Lancée par `odoo upgrade_code`, la commande ajoute aussi les modules d'Odoo aux fichiers à réécrire.
- Les données de la base :
  - le service officiel d'Odoo rend une base Enterprise et demande un abonnement Enterprise ;
  - pour une base Community, la référence est OpenUpgrade (OCA), une version à la fois ; vérifier que la version visée est couverte.
- Tes propres modules : leurs scripts de migration.

## Bonnes habitudes

1. Un changement de structure, une nouvelle version dans le manifeste.
2. `pre` pour la structure, `post` pour les données.
3. Toujours tester sur une copie neutralisée.
4. Une sauvegarde avant de toucher la vraie base.
5. `upgrade_code` pour le code, OpenUpgrade pour les données Community.
