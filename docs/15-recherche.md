# 15 · Recherche : champs, filtres, regroupements, panneau

Objectif : choisir ce que la barre de recherche trouve, ajouter des filtres en un clic, des regroupements et un panneau à gauche de la liste.

Références dans Odoo : `sale/views/sale_order_views.xml` (`view_sales_order_filter`, contexte `search_default_` de l'action des devis), `base/views/ir_module_views.xml` (filtres, regroupements et `searchpanel` de l'écran Applications).

Tout est dans `views/construction_site_views.xml` : un enregistrement `construction_site_view_search`, déclaré avant l'action.

## 15-1 · La vue de recherche

```xml
<search>
    <field name="name" filter_domain="['|', ('name', 'ilike', self), ('reference', 'ilike', self)]"/>
    <field name="partner_id"/>
    <field name="tag_ids"/>
</search>
```

- Sans vue de recherche, Odoo cherche seulement dans le nom.
- Chaque `field` ajoute une proposition (« Rechercher Client pour : … »).
- `filter_domain` : où chercher. `self` est le texte tapé ; `'|'` placé devant deux conditions signifie « ou ».

## 15-2 · Filtres et regroupements

```xml
<filter name="filter_todo" string="To Start" domain="[('state', '=', 'todo')]"/>
<filter name="filter_in_progress" string="In Progress" domain="[('state', '=', 'in_progress')]"/>
<separator/>
<filter name="filter_public" string="Public Contract" domain="[('is_public', '=', True)]"/>
<separator/>
<filter name="filter_start_date" string="Start Date" date="start_date"/>
<group>
    <filter name="group_state" string="Status" context="{'group_by': 'state'}"/>
    <filter name="group_partner" string="Customer" context="{'group_by': 'partner_id'}"/>
    <filter name="group_start_date" string="Start Date" context="{'group_by': 'start_date'}"/>
</group>
```

- Filtres sans `separator` entre eux : combinés avec « ou ». Un `separator` ouvre un nouveau groupe : les groupes se combinent avec « et ».
- `date="start_date"` : sous-menu ce mois-ci, mois, trimestre, année.
- `group_by` dans le contexte : regroupement, avec les totaux.

Traduction : les libellés existent déjà dans `fr.po` (pour les champs), mais Odoo traduit les textes d'une vue par leur référence. Sous chaque texte, ajouter la référence à la nouvelle vue, dans le `.pot` et dans `fr.po` :

```po
#: model:ir.model.fields,field_description:construction_site.field_construction_site__state
#: model_terms:ir.ui.view,arch_db:construction_site.construction_site_view_search
msgid "Status"
msgstr "État"
```

Sans ces lignes : To Start, In Progress, Status… en anglais.

## 15-3 · Panneau de recherche et filtre par défaut

```xml
<searchpanel>
    <field name="state" enable_counters="1"/>
    <field name="tag_ids" select="multi" enable_counters="1"/>
</searchpanel>
```

Dans l'action :

```xml
<field name="context">{'search_default_filter_todo': 1, 'search_default_filter_in_progress': 1}</field>
```

- `enable_counters` : le nombre d'enregistrements par valeur ; `select="multi"` : cases à cocher.
- `search_default_<nom du filtre>` : filtre coché dès l'ouverture.
- Panneau : un champ avec peu de valeurs, toujours visible. Filtres : n'importe quel domaine, combinables.
- Retirer le champ `context` du XML ne le vide pas en base à la mise à niveau : écrire `<field name="context">{}</field>`.
