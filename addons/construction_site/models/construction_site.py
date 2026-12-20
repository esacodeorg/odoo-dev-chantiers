from odoo import fields, models


class ConstructionSite(models.Model):
    _name = 'construction.site'
    _description = 'Chantier'

    name = fields.Char(string='Nom du chantier', required=True)
    customer = fields.Char(string='Client')
    start_date = fields.Date(string='Date de début', default=fields.Date.today)
    budget = fields.Float(string='Budget (FCFA)')
    state = fields.Selection(
        [
            ('todo', 'À démarrer'),
            ('in_progress', 'En cours'),
            ('done', 'Terminé'),
        ],
        string='État',
        default='todo',
    )
    description = fields.Text(string='Description')
