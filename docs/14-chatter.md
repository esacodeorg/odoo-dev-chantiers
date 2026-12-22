# 14 · Le chatter : suivi, activités, messages

Objectif : un historique des modifications, des activités et des notes sur chaque chantier, avec ce qu'Odoo fournit déjà.

Références dans Odoo : `sale/models/sale_order.py` (`_inherit`, `tracking=True`), `sale/views/sale_order_views.xml` (`<chatter/>`), `mail/models/mail_activity_mixin.py` (`activity_schedule`), `mail/models/mail_thread.py` (`message_post`).

## 14-1 · Suivre les modifications

Manifeste : le chatter vient du module `mail`.

```python
'depends': ['base', 'mail'],
```

Modèle : `_name` crée notre modèle, `_inherit` lui ajoute les fonctions des mixins.

```python
class ConstructionSite(models.Model):
    _name = 'construction.site'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    partner_id = fields.Many2one('res.partner', string='Customer', tracking=True)
    state = fields.Selection([...], default='todo', tracking=True)
    budget = fields.Monetary(string='Budget', currency_field='currency_id', tracking=True)
```

Vue formulaire : la balise `<chatter/>`, juste après la feuille.

```xml
    </sheet>
    <chatter/>
</form>
```

- `tracking=True` : chaque changement du champ laisse un message (« ancienne valeur → nouvelle valeur »).
- `_inherit` seul complète un modèle existant (étape 12) ; avec `_name`, on crée notre modèle et `mail.thread` reste intact.
- Manifeste et Python modifiés : redémarrer, puis mettre à niveau.
- Les champs ajoutés par les mixins (Abonnés, Activités, Messages…) sont dans l'export de traduction : leurs libellés français viennent du `fr.po` du module `mail`.

## 14-2 · Planifier une activité depuis le code

```python
@api.model_create_multi
def create(self, vals_list):
    ...
    sites = super().create(vals_list)
    for site in sites:
        site.activity_schedule(
            'mail.mail_activity_data_todo',
            date_deadline=fields.Date.add(fields.Date.today(), days=7),
            summary=self.env._("Plan the site visit"),
        )
    return sites
```

- Après `super().create` : avant, le chantier n'existe pas encore.
- Ne pas oublier `return sites`.
- L'activité apparaît dans le chatter et dans l'horloge des activités, en haut à droite.

## 14-3 · Écrire dans le chatter depuis le code

```python
def write(self, vals):
    ...
    res = super().write(vals)
    if vals.get('state') == 'done':
        for site in self:
            site.message_post(body=self.env._("The site is finished."))
    return res
```

- Sans `subtype_xmlid`, Odoo prend `mail.mt_note` : une note interne, pas d'e-mail.
- `subtype_xmlid='mail.mt_comment'` : le message part aux abonnés du chantier.

## Traductions

Avant de compiler, chaque nouveau texte va dans le `.pot` et dans `fr.po` :

```po
msgid "Plan the site visit"
msgstr "Planifier la visite du chantier"

msgid "The site is finished."
msgstr "Le chantier est terminé."
```
