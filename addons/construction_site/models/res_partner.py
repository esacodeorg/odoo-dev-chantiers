from odoo import api, fields, models


class ResPartner(models.Model):
    # Vidéo 12 : on complète le modèle Contact d'Odoo
    _inherit = 'res.partner'

    site_ids = fields.One2many('construction.site', 'partner_id', string='Construction Sites')
    # store=True sur res.partner : mise à niveau en ligne de commande (vidéo 12-2)
    site_count = fields.Integer(string='Site Count', compute='_compute_site_count', store=True)

    @api.depends('site_ids')
    def _compute_site_count(self):
        for partner in self:
            partner.site_count = len(partner.site_ids)
