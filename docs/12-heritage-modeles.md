# 12 · Héritage de modèles : `_inherit`, `create`, `write`

Objectif : compléter le modèle Contact d'Odoo (nombre de chantiers par client), comprendre le piège du démarrage, et modifier `create` et `write`.

Références dans Odoo : `sale/models/res_partner.py` (`_inherit = "res.partner"`), `sale/models/sale_order.py` (`create`, `write`).

## 12-1 · Compléter un modèle d'Odoo

`models/res_partner.py` :

```python
from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    site_ids = fields.One2many('construction.site', 'partner_id', string='Construction Sites')
    site_count = fields.Integer(string='Site Count', compute='_compute_site_count')

    @api.depends('site_ids')
    def _compute_site_count(self):
        for partner in self:
            partner.site_count = len(partner.site_ids)
```

- `_inherit` sans `_name` : on complète le modèle existant, sans toucher au code d'Odoo.
- Nouveau fichier Python : `from . import res_partner` dans `models/__init__.py`.
- `res.users` s'appuie sur `res.partner` (`_inherits`) : nos champs y apparaissent aussi.

**Traduire avant de compiler.** Ajouter l'entrée dans `i18n/construction_site.pot` **et** dans `i18n/fr.po`. Odoo lit `fr.po` à travers le `.pot` : une entrée absente du `.pot` est ignorée.

```po
#. module: construction_site
#: model:ir.model.fields,field_description:construction_site.field_res_partner__site_count
#: model:ir.model.fields,field_description:construction_site.field_res_users__site_count
msgid "Site Count"
msgstr "Nombre de chantiers"
```

Vérification : Paramètres › Technique › Champs (mode développeur), recherche `site_count`.

## 12-2 · Le piège du démarrage

```python
site_count = fields.Integer(string='Site Count', compute='_compute_site_count', store=True)
```

Après un simple redémarrage, chaque page renvoie `Internal Server Error`. Le journal (`docker compose logs odoo`) :

```
psycopg2.errors.UndefinedColumn: column res_partner.site_count does not exist
```

Le code déclare une colonne que la table n'a pas encore. Toute page lit les contacts (à commencer par l'utilisateur connecté) : impossible d'atteindre Applications › Mettre à niveau.

Mise à niveau en ligne de commande :

```bash
docker compose run --rm odoo odoo -u construction_site -d chantiers --stop-after-init
```

Règle : champ stocké ajouté à `res.partner`, `res.users` ou `res.company` → mise à niveau en ligne de commande. Sinon : redémarrage, puis Mettre à niveau.

## 12-3 · Modifier `create` et `write`

```python
@api.model_create_multi
def create(self, vals_list):
    for vals in vals_list:
        if not vals.get('reference'):
            vals['reference'] = self.env['ir.sequence'].next_by_code('construction.site')
    return super().create(vals_list)

def write(self, vals):
    if 'partner_id' in vals and any(site.state == 'done' for site in self):
        raise UserError(self.env._("You cannot change the customer of a finished site."))
    return super().write(vals)
```

- On ajoute notre logique, puis on appelle `super()` et on retourne son résultat. Sans `super()`, plus rien n'est enregistré.
- La référence est tirée à l'enregistrement : plus de trou quand un formulaire est abandonné. Le `default` du champ est retiré.

**Correction de l'étape 10.** Au redémarrage, Odoo avertit : `inconsistent 'store' for computed fields`. Un champ stocké (`progress`) et un non stocké (`task_count`) ne doivent pas partager la même méthode : deux méthodes `_compute_task_count` et `_compute_progress`.
