# 23 · Rapports PDF (QWeb)

Objectif : imprimer une fiche chantier en PDF, avec l'en-tête de la société, depuis la fiche ou depuis la liste.

Références dans Odoo : `sale/report/ir_actions_report.xml` (action `action_report_pro_forma_invoice`), `sale/report/ir_actions_report_templates.xml` (modèle du devis).

## 23-1 · Premier rapport

`report/construction_site_report.xml` contient deux morceaux.

L'action, rangée dans le menu de la fiche (icône imprimante) :

```xml
<record id="action_report_construction_site"
        model="ir.actions.report">
    <field name="name">Site Sheet</field>
    <field name="model">construction.site</field>
    <field name="report_type">qweb-pdf</field>
    <field name="report_name">construction_site.report_site</field>
    <field name="binding_model_id" ref="model_construction_site"/>
    <field name="binding_type">report</field>
</record>
```

Le modèle QWeb :

```xml
<template id="report_site">
    <t t-call="web.html_container">
        <t t-foreach="docs" t-as="doc">
            <t t-call="web.external_layout">
                <div class="page">
                    <h2 t-field="doc.name"/>
                    <p>Reference: <span t-field="doc.reference"/></p>
                </div>
            </t>
        </t>
    </t>
</template>
```

- `report_name` : `module.identifiant_du_template`.
- `docs` : les chantiers imprimés ; une page par chantier.
- `web.external_layout` : en-tête, pied de page et mise en page de la société.
- `t-field` : affiche un champ avec le bon format (date, montant, contact).

Fichier ajouté au manifeste : redémarrer, puis mettre à niveau.

**PDF sans en-tête ni style ?** wkhtmltopdf, qui fabrique le PDF, rappelle Odoo à l'adresse du site (`web.base.url`). Si cette adresse ne répond pas depuis le serveur (par exemple `ODOO_PORT` différent de 8069 avec Docker), créer le paramètre système `report.url` = `http://localhost:8069` (Paramètres › Technique › Paramètres système, mode développeur).

## 23-2 · Le contenu de la fiche

- Une rangée `row` et des colonnes `col` : titre en `<strong>`, valeur en `t-field` (client, responsable, date de début, budget avec sa devise).
- Le tableau des tâches : `t-if="doc.task_ids"`, `t-foreach="doc.task_ids" t-as="task"`, `t-if` / `t-else` pour Oui / Non, et un paragraphe `t-else` quand il n'y a aucune tâche.
- **Jamais de `t-field` directement sur un `<td>`** : erreur « QWeb widgets do not work correctly on 'td' elements » à l'impression. Mettre un `<span t-field="…"/>` dans la cellule.

XML seulement : mettre à niveau.

## 23-3 · Bouton, nom du fichier, plusieurs chantiers, logo

- `print_report_name` : expression Python, `object` = l'enregistrement imprimé. Ici `object.name` → `Immeuble Treichville.pdf`. Utilisé seulement pour un seul enregistrement ; sinon le fichier prend le nom du rapport.
- Bouton dans l'en-tête de la fiche :

```xml
<button name="%(action_report_construction_site)d"
        type="action" string="Print"/>
```

- Dans le manifeste, le rapport est chargé **avant** la vue qui utilise son identifiant (sinon une installation neuve échoue).
- Depuis la liste : cocher plusieurs chantiers, Imprimer › Fiche chantier → un seul PDF, une page par chantier.
- Logo, couleurs, police, agencement : Paramètres › Sociétés › Configurer la mise en page du document. Aucun code : `external_layout` lit ces réglages.

## Traductions

Nouveaux textes : Site Sheet (Fiche chantier), Reference: (Référence :), les titres en `<strong>`, Yes, No tasks yet., Print (Imprimer).

Les textes déjà présents dans le `.pot` (Tasks, Task, Done, No) reçoivent une ligne de référence `#: model_terms:ir.ui.view,arch_db:construction_site.report_site` : elle indique à Odoo où utiliser la traduction.

`print_report_name` est exporté dans le `.pot` (`msgid "object.name"`) : ne pas le traduire, c'est du code.
