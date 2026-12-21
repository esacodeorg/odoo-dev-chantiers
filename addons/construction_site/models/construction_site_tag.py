from random import randint

from odoo import fields, models


class ConstructionSiteTag(models.Model):
    _name = 'construction.site.tag'
    _description = 'Construction Site Tag'

    def _get_default_color(self):
        return randint(1, 11)

    name = fields.Char(string='Name', required=True)
    color = fields.Integer(string='Color', default=_get_default_color)
