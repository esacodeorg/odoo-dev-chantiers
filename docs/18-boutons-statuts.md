# 18 · Boutons d'action et statuts

Objectif : faire avancer un chantier avec des boutons dans l'en-tête de la fiche, au lieu de cliquer sur la barre de statut.

Références dans Odoo : `sale/views/sale_order_views.xml` (en-tête de la commande : `action_confirm`, `action_cancel` avec `confirm`, `action_draft`), `sale/models/sale_order.py` (`action_confirm`, `_action_cancel`).

## 18-1 · Démarrer et Terminer

```python
def action_start(self):
    self.write({'state': 'in_progress'})

def action_done(self):
    self.write({'state': 'done'})
```

```xml
<header>
    <button name="action_start" type="object"
            string="Start" class="btn-primary"
            invisible="state != 'todo'"/>
    <button name="action_done" type="object"
            string="Mark as Done" class="btn-primary"
            invisible="state != 'in_progress'"/>
    <field name="state" widget="statusbar"/>
</header>
```

- `type="object"` appelle la méthode ; c'est un `write`, donc le suivi, le message de fin (vidéo 14) et la contrainte des tâches (vidéo 11) s'appliquent.
- La barre de statut n'est plus cliquable : les changements d'état passent par les boutons.

## 18-2 · Annuler, avec confirmation

```python
('cancel', 'Cancelled'),   # nouvel état

def action_cancel(self):
    self.write({'state': 'cancel'})

def action_reset(self):
    self.write({'state': 'todo'})
```

```xml
<button name="action_cancel" type="object"
        string="Cancel" confirm="Cancel this site?"
        invisible="state not in ('todo', 'in_progress')"/>
<button name="action_reset" type="object"
        string="Reset" invisible="state != 'cancel'"/>
<field name="state" widget="statusbar"
       statusbar_visible="todo,in_progress,done"/>
```

- `confirm` pose une question avant d'exécuter ; le texte se traduit comme un libellé.
- `statusbar_visible` : les états affichés en temps normal ; « Annulé » n'apparaît que si c'est l'état du chantier.
- Dans la liste, `decoration-muted="state == 'cancel'"` grise la pastille.
- Annuler garde l'historique, contrairement à une suppression.

## 18-3 · Vérifier avant d'agir

```python
def action_start(self):
    for site in self:
        if not site.partner_id:
            raise UserError(self.env._("Choose a customer first."))
    self.write({'state': 'in_progress'})
```

`required="state != 'todo'"` dans la vue se vérifie à l'enregistrement, avec l'état affiché : il ne protège pas le bouton. La règle va dans la méthode.

## Traductions

Démarrer, Terminer, Annulé, Annuler, Annuler ce chantier ?, Remettre à démarrer, Choisissez d'abord un client.
