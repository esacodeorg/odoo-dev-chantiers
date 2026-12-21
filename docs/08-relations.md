# 08 · Relations : Many2one, One2many, Many2many

Objectif : relier les chantiers aux contacts, à leurs tâches et à des étiquettes.

| Relation | Sens | Exemple | En base |
|---|---|---|---|
| `Many2one` | plusieurs → un | `partner_id` : le client | une colonne `partner_id` |
| `One2many` | un → plusieurs | `task_ids` : les tâches | aucune colonne, lit le `site_id` d'en face |
| `Many2many` | plusieurs ↔ plusieurs | `tag_ids` : les étiquettes | une table de liaison |

Référence dans Odoo : `base/models/res_partner.py` (`parent_id`, `child_ids`, `category_id`).

## 08-1 · Many2one : le client devient un contact

```python
partner_id = fields.Many2one('res.partner', string='Client')
```

On ne recrée pas les contacts : on pointe vers `res.partner`. Dans la fiche, taper un nom puis **Créer et modifier...** pour créer le contact sans quitter le chantier.

L'ancien champ texte `customer` est remplacé : sa colonne n'est plus utilisée, les clients déjà saisis sont à choisir à nouveau parmi les contacts.

## 08-2 · One2many : les tâches

Un nouveau modèle = un fichier (`models/construction_site_task.py`), un import dans `models/__init__.py`, une ligne dans `security/ir.access.csv`.

```python
# construction_site_task.py
site_id = fields.Many2one('construction.site', string='Chantier', required=True, ondelete='cascade')

# construction_site.py
task_ids = fields.One2many('construction.site.task', 'site_id', string='Tâches')
```

- Un `One2many` s'appuie toujours sur un `Many2one` de l'autre côté : son deuxième argument en donne le nom.
- `ondelete='cascade'` : supprimer le chantier supprime ses tâches. Sans précision, un `Many2one` obligatoire vaut `restrict` (suppression refusée tant qu'il reste des tâches), un `Many2one` facultatif vaut `set null`.
- Vue : `<list editable="bottom">` dans le champ `task_ids` pour saisir les lignes directement dans la fiche.

## 08-3 · Many2many : les étiquettes

```python
tag_ids = fields.Many2many('construction.site.tag', string='Étiquettes')
```

- Odoo crée la table de liaison `construction_site_construction_site_tag_rel` (une ligne par lien). `relation`, `column1`, `column2` sont facultatifs.
- Vue : `widget="many2many_tags"` avec `options="{'color_field': 'color'}"`, comme pour les étiquettes des contacts.
- La croix d'une pastille retire seulement le lien : l'étiquette reste pour les autres chantiers.

## Appliquer

Python modifié et nouveaux modèles : `docker compose restart odoo`, puis Apps → `construction` → ⋮ → **Mettre à niveau**. Version `20.0.1.3.0`.
