# 13 · Héritage de vues : `inherit_id`, `position`, `xpath`

Objectif : afficher les chantiers dans la fiche et la liste des contacts d'Odoo, sans toucher à son code.

Références dans Odoo : `sale/views/res_partner_views.xml` (bouton intelligent), `base/views/res_partner_views.xml` (`view_partner_form`, `view_partner_tree`).

Tout est dans `views/res_partner_views.xml`, déclaré dans le manifeste.

## 13-1 · Compléter la fiche contact

```xml
<record id="action_partner_construction_sites" model="ir.actions.act_window">
    <field name="name">Construction Sites</field>
    <field name="res_model">construction.site</field>
    <field name="view_mode">list,form</field>
    <field name="domain">[('partner_id', '=', active_id)]</field>
    <field name="context">{'default_partner_id': active_id}</field>
</record>

<record id="view_partner_form_construction" model="ir.ui.view">
    <field name="name">res.partner.form.construction</field>
    <field name="model">res.partner</field>
    <field name="inherit_id" ref="base.view_partner_form"/>
    <field name="arch" type="xml">
        <div name="button_box" position="inside">
            <button class="oe_stat_button" type="action" icon="construction"
                    name="%(action_partner_construction_sites)d">
                <field string="Sites" name="site_count" widget="statinfo"/>
            </button>
        </div>
        <xpath expr="//page[@name='internal_notes']" position="before">
            <page string="Construction Sites" name="construction_sites">
                <field name="site_ids"/>
            </page>
        </xpath>
    </field>
</record>
```

- `inherit_id` : la vue d'Odoo à compléter.
- Un élément avec `name` se vise directement (`<div name="button_box">`). Sinon, `xpath`.
- `position` : `inside`, `before`, `after`, `attributes`. `replace` est à éviter : il casse les modules qui visent le même élément.
- Traduction : Odoo traduit par référence. Un texte déjà traduit a besoin d'une ligne `#:` pour chaque nouvel endroit où il apparaît (`.pot` et `fr.po`).

## 13-2 · Liste, attributs, sous-liste

```xml
<!-- dans la vue formulaire héritée -->
<field name="website" position="attributes">
    <attribute name="invisible">1</attribute>
</field>

<field name="site_ids">
    <list>
        <field name="reference"/>
        <field name="name"/>
        <field name="progress" widget="progressbar"/>
        <field name="state"/>
    </list>
</field>

<!-- liste des contacts -->
<record id="view_partner_list_construction" model="ir.ui.view">
    <field name="name">res.partner.list.construction</field>
    <field name="model">res.partner</field>
    <field name="inherit_id" ref="base.view_partner_tree"/>
    <field name="arch" type="xml">
        <field name="email" position="after">
            <field name="site_count" optional="show"/>
        </field>
    </field>
</record>
```

- `position="attributes"` cache un champ sans le supprimer.
- Une balise `<list>` dans un One2many choisit ses colonnes.
- `site_count` est stocké (étape 12) : la colonne se trie.

## 13-3 · Retrouver et réparer

- Mode développeur › Paramètres › Technique › Vues › `base.view_partner_form` › onglet **Vues héritées** : tous les modules qui modifient la vue.
- Un xpath qui ne trouve rien bloque la mise à niveau :

```
L'élément '<xpath expr="//page[@name='internal_note']">' ne peut être localisé dans la vue parente
```

  La mise à niveau est annulée, l'ancienne version reste en place. La cause est en bas de la trace, avec le fichier et la vue.
- Viser un attribut `name` stable (`//page[@name='internal_notes']`), pas une position (`//notebook/page[3]`).
