from odoo import fields, models


class ConstructionSiteTask(models.Model):
    _name = 'construction.site.task'
    _description = 'Construction Site Task'

    name = fields.Char(string='Task', required=True)
    is_done = fields.Boolean(string='Done')
    # cascade : supprimer le chantier supprime ses tâches
    # Vidéo 33 : index sur le champ de recherche, comme order_id de sale.order.line
    site_id = fields.Many2one(
        'construction.site', string='Site', required=True,
        ondelete='cascade', index=True)
