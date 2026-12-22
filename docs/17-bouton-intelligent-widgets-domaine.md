# 17 · Bouton intelligent, widgets, domaine et valeur par défaut

Objectif : une fiche de chantier plus utile, avec ses tâches à un clic, une priorité visible et un responsable.

Références dans Odoo : `sale/views/sale_order_views.xml` (`oe_button_box`), `sale/models/sale_order.py` (`action_view_invoice`), `project/views/project_task_views.xml` (`widget="priority"`), `crm/models/crm_lead.py` (`user_id`).

## 17-1 · Bouton intelligent

```python
def action_view_tasks(self):
    self.ensure_one()
    return {
        'type': 'ir.actions.act_window',
        'res_model': 'construction.site.task',
        'view_mode': 'list,form',
        'domain': [('site_id', '=', self.id)],
        'context': {'default_site_id': self.id},
        'name': self.env._("Tasks"),
    }
```

```xml
<div class="oe_button_box" name="button_box">
    <button name="action_view_tasks" type="object"
            class="oe_stat_button" icon="checklist">
        <field name="task_count" widget="statinfo"
               string="Tasks"/>
    </button>
</div>
```

- `type="object"` appelle la méthode Python du même nom.
- `domain` choisit les enregistrements affichés ; `context` transmet des informations. `default_site_id` remplit le chantier des nouvelles tâches.
- Le titre est placé en dernier : sinon, l'extracteur de traductions d'Odoo 20 lit le tuple du domaine comme un texte à traduire.
- Une vue liste dédiée aux tâches (`construction_site_task_view_list`), modifiable en bas.

## 17-2 · Widgets

```python
priority = fields.Selection(
    [('0', 'Normal'), ('1', 'High')],
    string='Priority', default='0',
)
```

```xml
<field name="priority" widget="priority"/>
<field name="state" widget="badge"
       decoration-info="state == 'todo'"
       decoration-warning="state == 'in_progress'"
       decoration-success="state == 'done'"/>
```

Un widget change l'affichage et la saisie, jamais la donnée stockée.

## 17-3 · Domaine et valeur par défaut

```python
user_id = fields.Many2one(
    'res.users', string='Site Manager', tracking=True,
    default=lambda self: self.env.user,
    domain=[('share', '=', False)],
)
```

```xml
<field name="user_id" widget="many2one_avatar_user"/>
```

- `default` avec une lambda : calculé à chaque création (l'utilisateur connecté).
- `domain` sur le champ : valable dans toutes les vues ; `share = False` écarte les utilisateurs du portail.
- À la mise à niveau, les chantiers existants reçoivent la valeur par défaut, calculée pour l'utilisateur qui fait la mise à niveau (OdooBot).

## Traductions

Ajoutées au `.pot` et à `fr.po` avant la mise à niveau : Priorité, Normale, Haute, Responsable, et la référence `code:` de « Tasks ».
