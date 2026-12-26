# 29 · Le site web : une page publique, un menu, un bloc, du style

Objectif : montrer les chantiers publiés à tous les visiteurs, sur le site web d'Odoo, avec un menu, un lien dans le pied de page, une bannière à glisser dans les pages, et un style à nous.

Références dans Odoo : `website_customer` (page publique « Nos références » : route `website=True`, `sudo()`, `website_published`, template `t-call="website.layout"`), `website_blog/data/website_blog_data.xml` (menu `website.menu`), `web/views/webclient_templates.xml` (ligne du copyright), `website/views/snippets/` (`s_title.xml`, `snippets.xml`), `website/__manifest__.py` (`web.assets_frontend`).

## 29-1 · Une page publique

- Manifeste : `website` dans `depends`. Odoo l'installe tout seul à la mise à niveau, puis ouvre l'assistant du site (« Passer et commencer de zéro »).
- Modèle : `_inherit` ajoute `website.published.mixin`, qui apporte `is_published`. Dans la fiche : `<field name="is_published" widget="boolean_toggle"/>`.
- Contrôleur : `@http.route('/sites', type='http', auth='public', website=True)`, recherche en `sudo()` filtrée sur `is_published`, puis `request.render('construction_site.website_sites', ...)`.
- Template : `t-call="website.layout"`, une `div id="wrap"`, une carte par chantier (nom, état, progression ; jamais le budget).
- Un visiteur anonyme n'a aucun droit sur les chantiers : `sudo()` est nécessaire, le filtre et le choix des champs affichés font la sécurité.

## 29-2 · Menu et pied de page

- `data/website_menu_data.xml` : un `website.menu` (`/sites`, parent `website.main_menu`, séquence 20, juste après Accueil). Odoo le recopie dans chaque site web ; il disparaît si on désinstalle le module.
- Pied de page : un template qui hérite de `website.layout`, `xpath` sur `span[hasclass('o_footer_copyright_name')]`, `position="inside"`, un lien vers `/sites`.
- Traductions : `Follow our sites` → `Suivez nos chantiers`, et une référence `model:website.menu` pour `Our Sites`.

## 29-3 · Notre bloc de construction

- `views/snippets/s_sites_banner.xml` : un template avec une `section class="s_sites_banner"` (titre, phrase, bouton vers `/sites`).
- Enregistrement : un template qui hérite de `website.snippets`, `xpath` sur `snippets[@id='snippet_structure']`, puis `<t t-snippet="construction_site.s_sites_banner" string="Our Sites" group="intro"/>`.
- Dans l'éditeur : Site web › Modifier › Blocs › Intro, recherche « chantiers ». Poser un bloc copie son contenu dans la page : modifier le fichier ne change pas les blocs déjà posés.

## 29-4 · Le style : SCSS

- `static/src/website/website.scss` : `.o_site_card` (ligne de couleur `$primary`, ombre, survol) et `.s_sites_banner` (dégradé, texte blanc).
- Manifeste : le back-office et le site ont chacun leur paquet. `web.assets_backend` ne prend plus que `site_dashboard/*` et `floor_field/*` ; `web.assets_frontend` prend `website/*`.
- `$primary` est remplacée par la couleur du thème à la compilation : changer les couleurs dans l'onglet Thème de l'éditeur met nos cartes à jour.
