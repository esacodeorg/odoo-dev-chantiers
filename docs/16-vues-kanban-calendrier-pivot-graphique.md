# 16 · Vues kanban, calendrier, pivot et graphique

Objectif : voir les chantiers autrement que dans une liste, et analyser les budgets.

Références dans Odoo : `sale/views/sale_order_views.xml` (`view_sale_order_kanban`, `view_sale_order_calendar`, `view_sale_order_pivot`, `view_sale_order_graph`).

Tout est dans `views/construction_site_views.xml`. Aucun texte nouveau à traduire : les vues reprennent les libellés des champs.

## 16-1 · Kanban

```xml
<kanban default_group_by="state">
    <field name="currency_id"/>
    <templates>
        <t t-name="card">
            <field name="name" class="fw-bold fs-5"/>
            <field name="partner_id"/>
            <field name="tag_ids" widget="many2many_tags"/>
            <footer>
                <field name="reference" class="text-muted"/>
                <field name="budget" widget="monetary" class="ms-auto fw-bold"/>
            </footer>
        </t>
    </templates>
</kanban>
```

- `t-name="card"` : la carte ; les champs s'écrivent directement, mis en forme avec des classes Bootstrap.
- `default_group_by="state"` : une colonne par état.
- Glisser une carte change l'état : Odoo appelle `write`. Le suivi, le message de fin de chantier et les contraintes s'appliquent.

## 16-2 · Calendrier

```xml
<calendar date_start="start_date" color="partner_id" mode="month">
    <field name="currency_id" invisible="1"/>
    <field name="partner_id"/>
    <field name="budget" widget="monetary"/>
</calendar>
```

- `date_start` place l'événement, `color` donne une couleur par valeur, `mode` choisit l'échelle.
- Les champs à l'intérieur s'affichent au clic sur un événement.
- Pour une durée : un champ de fin et l'attribut `date_stop`.

## 16-3 · Pivot et graphique

```xml
<pivot>
    <field name="partner_id" type="row"/>
    <field name="state" type="col"/>
    <field name="budget" type="measure"/>
</pivot>

<graph type="bar">
    <field name="partner_id"/>
    <field name="budget" type="measure"/>
</graph>
```

- Une mesure est un nombre stocké en base ; Odoo en fait la somme par défaut (`aggregator='avg'` sur le champ pour une moyenne).

## Action

```xml
<field name="view_mode">list,kanban,calendar,pivot,graph,form</field>
```

Chaque type de vue listé ajoute son bouton en haut à droite.
