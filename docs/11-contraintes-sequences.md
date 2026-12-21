# 11 · Contraintes, erreurs, valeurs par défaut, séquences

Objectif : refuser les données incohérentes, interdire la suppression d'un chantier démarré, et numéroter chaque nouveau chantier.

Références dans Odoo : `base/models/ir_cron.py` (`models.Constraint`), `base/models/ir_actions.py` (`@api.constrains`), `base/models/ir_config_parameter.py` (`@api.ondelete`), `stock/data/stock_sequence_data.xml` et `stock/models/stock_orderpoint.py` (séquence).

## 11-1 · Contraintes

```python
from odoo.exceptions import UserError, ValidationError

_check_budget_positive = models.Constraint(
    'CHECK(budget >= 0)',
    "The budget cannot be negative.",
)

@api.constrains('state', 'task_ids')
def _check_tasks_done(self):
    for site in self:
        if site.state == 'done' and site.task_ids.filtered(lambda task: not task.is_done):
            raise ValidationError(self.env._("All tasks must be done before closing the site."))
```

- `models.Constraint` : règle SQL, contrôlée par la base. Créée à la mise à niveau.
- `@api.constrains` : règle en Python, vérifiée à chaque enregistrement qui modifie un des champs listés.
- Dans les deux cas, rien n'est enregistré.

## 11-2 · Empêcher une suppression

```python
@api.ondelete(at_uninstall=False)
def _unlink_except_started(self):
    for site in self:
        if site.state != 'todo':
            raise UserError(self.env._("You cannot delete a site that has already started."))
```

- `@api.ondelete` est appelé avant chaque suppression. `at_uninstall=False` : le contrôle est ignoré à la désinstallation du module.
- `ValidationError` : les données sont fausses. `UserError` : l'action est refusée.

## 11-3 · Valeurs par défaut et séquence

Trois formes de `default` : une valeur (`default='todo'`), une fonction sans parenthèses (`default=fields.Date.today`), une lambda quand on a besoin de `self` (`default=lambda self: self.env.company`).

`data/construction_site_sequence.xml` :

```xml
<data noupdate="1">
    <record id="seq_construction_site" model="ir.sequence">
        <field name="name">Construction Site</field>
        <field name="code">construction.site</field>
        <field name="prefix">CH/%(year)s/</field>
        <field name="padding">4</field>
        <field name="company_id"></field>
    </record>
</data>
```

```python
reference = fields.Char(
    string='Reference', copy=False, readonly=True,
    default=lambda self: self.env['ir.sequence'].next_by_code('construction.site'),
)
```

```xml
<field name="reference" force_save="1"/>
```

- `noupdate="1"` : la séquence est créée une fois, puis jamais écrasée (le compteur est conservé).
- `company_id` vide : la séquence vaut pour toutes les sociétés. Sans cette ligne, elle appartient à la société active à l'installation, et `next_by_code` ne renvoie rien dans les autres.
- `force_save="1"` : un champ `readonly` n'est pas envoyé à l'enregistrement ; sans cet attribut, Odoo recalcule le défaut et tire un second numéro.
- Le numéro est tiré à l'ouverture du formulaire : un formulaire abandonné laisse un trou. Pour tirer le numéro à l'enregistrement, on surchargera `create` (étape 12).
- Les chantiers existants n'ont pas de référence : une valeur par défaut ne sert qu'à la création.

Fichier ajouté au manifest : redémarrer, puis mettre à niveau. Messages et libellés traduits dans `i18n/fr.po` ; les textes en `self.env._` demandent un redémarrage.
