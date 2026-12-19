# 04-05 · Ton premier module

Objectif : un menu **Chantiers** avec une liste et une fiche, en cinq fichiers. Vidéo 04 : manifeste et modèle. Vidéo 05 : droits d'accès, vues et menu.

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

## Installer

Applications → retirer le filtre « Applications » → **Mettre à jour la liste des applications** → chercher « chantiers » → Activer.

## Pièges Odoo 20

- `version` du manifeste : doit commencer par `20.0` (`20.0.1.0.0`), sinon le module est ignoré **sans message d'erreur**.
- Droits d'accès : `security/ir.access.csv` (le fichier `ir.model.access.csv` des versions précédentes n'existe plus).
- Vue liste : `<list>` (et non `<tree>`, avant la 18).
