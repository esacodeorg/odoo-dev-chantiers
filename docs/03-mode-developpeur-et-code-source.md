# 03 · Le mode développeur et le code source d'Odoo

Avant d'écrire du code, on apprend à **trouver** : le nom d'un champ, d'un modèle, d'une vue. Odoo donne tout, il suffit de savoir où regarder.

## Activer le mode développeur

- **Paramètres → Outils développeur → Activer le mode développeur** (en bas de page), ou
- ajouter `?debug=1` à l'adresse : `http://localhost:8069/odoo?debug=1`

Une icône 🐞 apparaît dans la barre du haut.

## Trouver le nom technique d'un champ

Survoler l'étiquette d'un champ dans une fiche : une bulle affiche le **champ** (`partner_id`), son **type** (`many2one`), le **modèle** (`sale.order`) et le **module** qui l'a créé.

## Voir les modèles, les champs, les vues

| Où | Ce qu'on y trouve |
|---|---|
| 🐞 → Modifier la vue : Formulaire | le XML de l'écran affiché |
| 🐞 → Voir les champs | tous les champs du modèle |
| Paramètres → Technique → Modèles | chaque modèle et ses champs |
| Paramètres → Technique → Vues | toutes les vues XML |
| Paramètres → Technique → Actions de fenêtre / Menus | actions et menus |

> On **regarde** ici, on ne modifie pas : une modification faite dans l'interface est perdue à la prochaine mise à jour. Le bon endroit, c'est notre module.

## Le code source d'Odoo

- Dépôt officiel : https://github.com/odoo/odoo, branche **20.0**.
- Les applications standard sont dans `addons/` (`addons/sale`, `addons/project`…), le cœur dans `odoo/`.
- Rechercher un nom de champ ou de vue sur GitHub (touche `t` pour chercher un fichier) montre comment Odoo l'a écrit : c'est le meilleur modèle à imiter.
- Dans Docker, le même code est dans le conteneur : `/usr/lib/python3/dist-packages/odoo/addons`.

```bash
docker compose exec odoo ls /usr/lib/python3/dist-packages/odoo/addons | head
```

## Chercher avant de coder : l'App Store

Une fonctionnalité manque ? Chercher d'abord sur https://apps.odoo.com (filtrer **version 20.0** et **Community**). Vérifier la licence, les avis et la date de mise à jour avant d'installer un module tiers.
