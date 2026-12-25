# 25 · Contrôleurs HTTP et portail client

Objectif : une première adresse web à nous, puis une page « Mes chantiers » dans le portail client, avec la fiche de chaque chantier et son PDF.

Références dans Odoo : `project/controllers/portal.py` (`/my/projects`), `project/data/portal_entry_data.xml` (carte du portail), `sale/controllers/portal.py` (`portal_order_page`).

## 25-1 · Le premier contrôleur

`controllers/main.py`, importé par `controllers/__init__.py` et par le `__init__.py` du module :

```python
class ConstructionSiteController(http.Controller):

    @http.route('/construction/hello', type='http', auth='public')
    def hello(self):
        return "Hello from Construction Sites!"

    @http.route('/construction/count', type='http', auth='user')
    def count(self):
        sites = request.env['construction.site'].search([])
        return f"You can see {len(sites)} sites."
```

- `type='http'` : la méthode renvoie une page web.
- `auth='public'` : tout le monde ; `auth='user'` : sans connexion, Odoo renvoie vers la page de connexion, puis revient à l'adresse.
- `request.env` : l'environnement de l'utilisateur connecté ; la recherche respecte ses droits.

Plusieurs bases sur le même serveur : la base est choisie à la connexion (`/web/login?db=…`).

## 25-2 · Mes chantiers dans le portail

- Manifeste : `portal` dans `depends`.
- `controllers/portal.py` : la classe hérite de `CustomerPortal`. `_prepare_portal_counter_values` renvoie le compteur `site_count` ; la route `/my/sites` (`auth='user'`) rend `construction_site.portal_my_sites` avec `_prepare_portal_layout_values()`.
- `data/portal_entry_data.xml` : la carte du portail est un enregistrement `portal.entry` (Odoo 20), avec `placeholder_count` = `site_count`.
- `views/construction_site_portal_templates.xml` : `portal.portal_layout`, `portal.portal_table`, et un héritage de `portal.portal_breadcrumbs`.
- Sécurité : une permission `ir.access` pour `base.group_portal`, en lecture, avec le domaine `[('partner_id', 'child_of', [user.commercial_partner_id.id])]`.

Donner l'accès : fiche du contact › engrenage › Donner accès au portail.

**Le client ne voit aucun chantier ?** L'assistant crée l'utilisateur dans la société active. Avec plusieurs sociétés (vidéo 22), elle doit être celle des chantiers du client.

## 25-3 · La fiche chantier

- Modèle : `portal.mixin` dans `_inherit` (jeton `access_token`, `access_url`), `_compute_access_url` → `/my/sites/<id>`, `_get_report_base_filename` (nom du PDF, demandé par `_show_report`).
- Route `/my/sites/<int:site_id>` en `auth='public'` : `_document_check_access` accepte l'utilisateur qui a le droit de lire, ou le visiteur qui a le bon jeton ; sinon retour vers `/my`. Avec `report_type`, `_show_report` renvoie le rapport de la vidéo 23.
- Dans la liste, `site.get_portal_url()` ; le bouton de téléchargement ajoute `report_type='pdf', download=True`.

Python modifié : redémarrer, puis mettre à niveau.

## Traductions

Nouvelles entrées : description de la carte, « There are no sites. », « Start Date: », « Download the site sheet ». Les termes déjà traduits (Chantiers, Tâches, Terminé, colonnes) reçoivent seulement la référence des nouvelles pages (`#: model_terms:ir.ui.view,arch_db:construction_site.portal_my_sites`) : sans elle, la page reste en anglais.
