# 10 · Champs calculés, onchange, nom affiché

Objectif : laisser Odoo calculer l'avancement de chaque chantier, prévenir l'utilisateur pendant la saisie, et choisir le nom affiché d'un chantier.

Références dans Odoo : `base/models/res_users.py` (`groups_count`), `base/models/res_partner.py` (`complete_name`), `base/models/decimal_precision.py` (`_onchange_digits_warning`), `base/models/res_country.py` (`_compute_display_name`).

## 10-1 · Un champ calculé

```python
from odoo import api, fields, models

task_count = fields.Integer(string='Task Count', compute='_compute_progress')
progress = fields.Float(string='Progress', compute='_compute_progress')

@api.depends('task_ids.is_done')
def _compute_progress(self):
    for site in self:
        done = len(site.task_ids.filtered('is_done'))
        site.task_count = len(site.task_ids)
        site.progress = 100 * done / site.task_count if site.task_count else 0
```

- `compute` : le nom de la méthode qui calcule. Une méthode peut calculer plusieurs champs.
- `@api.depends` : quand recalculer. Ici, à chaque tâche ajoutée, supprimée ou cochée, même avant d'enregistrer.
- Toujours boucler sur `self` : dans une liste, Odoo calcule plusieurs enregistrements d'un coup.
- Correction à l'étape 12 : `progress` étant stocké (10-2), il ne doit plus partager sa méthode avec `task_count` (non stocké). Voir [docs/12](12-heritage-modeles.md).
- Un champ calculé est en lecture seule.
- Vue : `<field name="progress" widget="progressbar"/>`.

## 10-2 · Stocker un champ calculé

Par défaut, un champ calculé n'a pas de colonne en base : impossible de trier, filtrer ou regrouper dessus.

```python
progress = fields.Float(string='Progress', compute='_compute_progress', store=True)
```

- `store=True` crée la colonne. À la mise à niveau, Odoo calcule la valeur pour les enregistrements existants.
- La valeur est réécrite à chaque changement listé dans `@api.depends` : un `depends` incomplet donne une valeur fausse en base.
- Règle : `store=True` quand on veut trier, filtrer ou regrouper.

Nouveaux libellés : exporter à nouveau le `.pot` et compléter `fr.po` (voir [docs/09](09-traduction.md)).

## 10-3 · onchange et nom affiché

```python
@api.onchange('start_date')
def _onchange_start_date(self):
    if self.start_date and self.start_date < fields.Date.today():
        return {
            'warning': {
                'title': self.env._("Start date in the past"),
                'message': self.env._("This site starts before today. Check the date."),
            }
        }
```

- `onchange` ne réagit que dans la fiche, quand l'utilisateur modifie le champ. Rien n'est enregistré.
- `compute` ou `onchange` : une valeur qui doit toujours être juste → `compute` ; prévenir pendant la saisie → `onchange`.
- `self.env._("...")` rend un texte du code traduisible. Après l'ajout de sa traduction dans `fr.po` : mise à niveau **et redémarrage**.

```python
@api.depends('name', 'partner_id.name')
def _compute_display_name(self):
    for site in self:
        site.display_name = f"{site.name} ({site.partner_id.name})" if site.partner_id else site.name
```

`display_name` est le nom qu'Odoo affiche partout : fil d'Ariane, listes déroulantes des champs qui pointent vers un chantier.
