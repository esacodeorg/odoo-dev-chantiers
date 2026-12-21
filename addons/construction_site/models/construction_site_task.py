from odoo import fields, models


class ConstructionSiteTask(models.Model):
    _name = 'construction.site.task'
    _description = 'Tâche de chantier'

    name = fields.Char(string='Tâche', required=True)
    is_done = fields.Boolean(string='Fait')
    # cascade : supprimer le chantier supprime ses tâches
    site_id = fields.Many2one('construction.site', string='Chantier', required=True, ondelete='cascade')
