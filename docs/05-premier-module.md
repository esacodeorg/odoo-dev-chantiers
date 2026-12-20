# 05-06 · Ton premier module

Objectif : un menu **Chantiers** avec une liste et une fiche, en cinq fichiers. Vidéo 05 : manifeste et modèle. Vidéo 06 : droits d'accès, vues et menu.

```
construction_site/
├── __init__.py                       charge le dossier models
├── __manifest__.py                   carte d'identité du module
├── models/
│   ├── __init__.py
│   └── construction_site.py          le modèle construction.site et ses champs
├── security/
│   └── ir.access.csv                 qui peut lire, créer, modifier, supprimer
└── views/
    └── construction_site_views.xml   liste, fiche, action, menus
```

## Conventions de nommage

Noms techniques (dossier, modèle, champs) : anglais, minuscules, sans espace ni accent, mots séparés par `_` (`construction_site`, `start_date`). Le modèle prend un point : `construction.site`, et sa table devient `construction_site`. Les libellés vus par l'utilisateur restent en français (`string='Date de début'`).

## Les fichiers `__init__.py`

Ils disent à Python quoi charger, une ligne chacun : `from . import models` à la racine, `from . import construction_site` dans `models/`. Un oubli et le modèle n'est jamais chargé.

## Installer

Applications → retirer le filtre « Applications » → **Mettre à jour la liste des applications** → chercher « chantiers » → Activer.

## Vérifier

Pas encore de menu à la fin de la vidéo 05 : c'est normal, les vues et les droits arrivent à la vidéo 06. Le modèle existe déjà :

- **Paramètres → Technique → Modèles** → `construction.site` : nos cinq champs, plus ceux qu'Odoo ajoute seul (`id`, `create_uid`, `create_date`, `write_uid`, `write_date`).
- Dans PostgreSQL : `docker compose exec db psql -U odoo -d chantiers -c "\d construction_site"`.

## Pièges Odoo 20

- `version` du manifeste : la convention est `20.0.` + la version du module (`20.0.1.0.0`). Une version courte (`1.0`) est complétée par Odoo, mais une version d'une autre série (`19.0.1.0.0`, module repris d'Odoo 19) rend le module **non installable**, avec un simple avertissement dans le journal (`docker compose logs odoo`).
- Droits d'accès : `security/ir.access.csv` (le fichier `ir.model.access.csv` des versions précédentes n'existe plus).
- Vue liste : `<list>` (et non `<tree>`, avant la 18).
