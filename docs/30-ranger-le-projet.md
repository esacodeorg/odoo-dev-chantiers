# 30 · Ranger le projet comme Odoo

Objectif : ranger le module comme Odoo range les siens, sans rien changer pour l'utilisateur. Un fichier de menus, une vue par modèle, un manifeste lisible.

Références dans Odoo : le module `sale` (`sale/__manifest__.py`, `sale/views/sale_menus.xml`, `sale/models/__init__.py`), et le même plan dans `crm`, `event`, `fleet`.

## 30-1 · Comment Odoo range un module

- Un dossier par sorte de fichier : `models/` (Python), `views/`, `security/`, `data/`, `report/`, `wizard/`, `controllers/`.
- Dans `views/`, un fichier par modèle : le nom du modèle, les points remplacés par des tirets bas, suivi de `_views.xml` (`sale.order` → `sale_order_views.xml`).
- Tous les menus dans un fichier à part (`sale_menus.xml`), imbriqués : l'imbrication remplace l'attribut `parent`.
- Le manifeste charge les fichiers de haut en bas : groupes de sécurité, rapports et données, assistants, vues, puis les menus en dernier, car ils utilisent les actions définies avant.
- Côté Python : un fichier par modèle et un `__init__.py` qui les importe en une seule instruction, par ordre alphabétique.

## 30-2 · Un fichier de menus

- `views/construction_site_menus.xml` : le menu racine, et dedans Tableau de bord (séquence 1) et Chantiers (séquence 10).
- Les anciens `menuitem` sont supprimés de `construction_site_views.xml` et du fichier du tableau de bord : un menu n'est défini qu'à un seul endroit.
- Le fichier est déclaré en dernier dans `data`. Placé avant les vues, la mise à niveau échoue avec `External ID not found`.
- Les identifiants XML ne changent pas : Odoo met à jour les menus, et leurs traductions restent valables.

## 30-3 · Une vue par modèle

- La liste des tâches passe dans `views/construction_site_task_views.xml` (même identifiant).
- `construction_site_dashboard.xml` devient `construction_site_dashboard_views.xml`.
- `models/__init__.py` : `from . import (...)`, par ordre alphabétique.
- Manifeste rangé par groupes commentés : sécurité, rapport puis données, assistant, vues, portail et site, menus.
- Ne pas renommer un identifiant XML en rangeant : Odoo créerait un nouvel enregistrement et supprimerait l'ancien (les modifications faites sur des données, un modèle d'e-mail ou une séquence seraient perdues).
