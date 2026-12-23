# 19 · Les assistants (wizards)

Objectif : annuler un ou plusieurs chantiers en saisissant un motif, dans une petite fenêtre.

Référence dans Odoo : `crm/wizard/crm_lead_lost.py` et `crm_lead_lost_views.xml` (« Marquer comme perdu »), bouton `Lost` dans `crm/views/crm_lead_views.xml`.

## 19-1 · Créer l'assistant

`wizard/construction_site_cancel.py` :

```python
class ConstructionSiteCancel(models.TransientModel):
    _name = 'construction.site.cancel'
    _description = 'Cancel Construction Site'

    site_ids = fields.Many2many('construction.site')
    reason = fields.Text(required=True)
```

- `TransientModel` : enregistrements temporaires, vidés automatiquement par Odoo.
- Il faut quand même un droit d'accès (`ir.access.csv`, opérations `cru`).
- `wizard/__init__.py`, et `from . import wizard` à la racine du module.

`wizard/construction_site_cancel_views.xml` : un formulaire avec un `<footer>` (le bouton `action_apply` et `special="cancel"`), et l'action :

```xml
<field name="target">new</field>
<field name="binding_model_id" ref="model_construction_site"/>
<field name="context">{
    'dialog_size': 'medium',
    'default_site_ids': active_ids,
}</field>
```

- `target="new"` : ouverture dans une fenêtre.
- `binding_model_id` : l'action apparaît dans le menu Actions des chantiers.
- `active_ids` : les chantiers sélectionnés (ou le chantier ouvert).

## 19-2 · Ouvrir l'assistant depuis un bouton

```xml
<button name="%(construction_site_cancel_action)d"
        type="action" string="Cancel"
        invisible="state not in ('todo', 'in_progress')"/>
```

- `type="action"` et l'identifiant entre `%(` et `)d` ; plus besoin de `confirm`.
- Dans le manifeste, le fichier de l'assistant est chargé **avant** la vue qui utilise son action (sinon : « External ID not found »).

## 19-3 · Plusieurs chantiers, garde-fou et message

```python
def action_apply(self):
    self.ensure_one()
    if self.site_ids.filtered(lambda s: s.state == 'done'):
        raise UserError(
            self.env._("A finished site cannot be cancelled."))
    body = Markup("<p><b>%s</b></p><p>%s</p>") % (
        self.env._("Cancellation reason"), self.reason)
    for site in self.site_ids:
        site.message_post(body=body)
    self.site_ids.action_cancel()
```

- Le menu Actions accepte n'importe quelle sélection : la règle va dans la méthode.
- En cas d'erreur, rien n'est écrit : tout ou rien.
- `Markup` : HTML sûr, le motif saisi est échappé.

## Traductions

Annulation de chantier, Annuler avec un motif, Motif, Pourquoi annuler ?, Annuler les chantiers, Abandonner, Un chantier terminé ne peut pas être annulé., Motif d'annulation.
