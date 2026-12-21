from odoo import fields, models


class ConstructionSiteTask(models.Model):
    _name = 'construction.site.task'
    _description = 'Construction Site Task'

    name = fields.Char(string='Task', required=True)
    is_done = fields.Boolean(string='Done')
    # cascade : supprimer le chantier supprime ses tâches
    site_id = fields.Many2one('construction.site', string='Site', required=True, ondelete='cascade')
