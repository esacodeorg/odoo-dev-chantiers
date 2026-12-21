from random import randint

from odoo import fields, models


class ConstructionSiteTag(models.Model):
    _name = 'construction.site.tag'
    _description = 'Étiquette de chantier'

    def _get_default_color(self):
        return randint(1, 11)

    name = fields.Char(string='Nom', required=True)
    color = fields.Integer(string='Couleur', default=_get_default_color)
