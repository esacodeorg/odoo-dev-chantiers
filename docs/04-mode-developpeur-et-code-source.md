# 04 · Le mode développeur et le code source d'Odoo

Avant d'écrire du code, on apprend à **trouver** : le nom d'un champ, d'un modèle, d'une vue. Odoo donne tout, il suffit de savoir où regarder.

## Activer le mode développeur

- **Paramètres → Outils développeur → Activer le mode développeur** (en bas de page), ou
- ajouter `?debug=1` à l'adresse : `http://localhost:8069/odoo?debug=1`

Une icône 🐞 apparaît dans la barre du haut.

## Trouver le nom technique d'un champ

En mode développeur, un petit **?** apparaît à côté de chaque étiquette. Le survoler affiche le **champ** (`partner_id`), son **type** (`many2one`), le **modèle** (`sale.order`) et le **module** qui l'a créé.

## Voir les modèles, les champs, les vues

| Où | Ce qu'on y trouve |
|---|---|
| 🐞 → Afficher : Form | le XML de l'écran affiché |
| 🐞 → Champs | tous les champs du modèle |
| 🐞 → Droits d'accès | qui peut lire, créer, modifier, supprimer |
| Paramètres → Technique → Structure de la base de données → Modèles / Champs | chaque modèle et ses champs |
| Paramètres → Technique → Interface utilisateur → Vues / Rubriques | toutes les vues XML et tous les menus |
| Paramètres → Technique → Actions → Actions de fenêtre | les actions qui ouvrent les écrans |

> On **regarde** ici, on ne modifie pas : une modification faite dans l'interface se perd à la mise à jour et n'est pas versionnée. Le bon endroit, c'est notre module.
>
> 🐞 → **Devenez un superutilisateur** donne tous les droits, sans aucune règle d'accès. Utile pour enquêter, jamais pour travailler au quotidien.

## Le code source d'Odoo

- Dépôt officiel : https://github.com/odoo/odoo, branche **20.0**.
- Les applications standard sont dans `addons/` (`addons/sale`, `addons/project`…), le cœur dans `odoo/`.
- Rechercher un nom de champ ou de vue sur GitHub (touche `t` pour chercher un fichier) montre comment Odoo l'a écrit : c'est le meilleur modèle à imiter.
- Dans Docker, le même code est dans le conteneur : `/usr/lib/python3/dist-packages/odoo/addons`.

```bash
docker compose exec odoo ls /usr/lib/python3/dist-packages/odoo/addons | head
```

## La documentation d'API intégrée (nouveau dans Odoo 20)

Ouvrir `http://localhost:8069/doc` : chaque modèle, ses champs et ses méthodes (`search_read`, `create`, `write`…), avec la route JSON correspondante (`/json/2/sale.order/search_read`). Le bouton **Run** exécute un appel d'essai ; il demande une **clé d'API** (Préférences de l'utilisateur → Sécurité du compte). On y reviendra dans la vidéo sur l'API externe.

## Quand l'activer ?

| Qui | Mode développeur |
|---|---|
| Développeur, administrateur | oui, pour enquêter et développer |
| Utilisateurs au quotidien | non : les menus techniques les perdent |
| Superutilisateur | seulement pour enquêter, jamais pour travailler |

## Chercher avant de coder : l'App Store

Une fonctionnalité manque ? Chercher d'abord sur https://apps.odoo.com (filtrer **version 20.0** et **Community**). Vérifier la licence, les avis et la date de mise à jour avant d'installer un module tiers.
