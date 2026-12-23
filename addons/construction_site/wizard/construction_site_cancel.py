from markupsafe import Markup

from odoo import fields, models
from odoo.exceptions import UserError


class ConstructionSiteCancel(models.TransientModel):
    _name = 'construction.site.cancel'
    _description = 'Cancel Construction Site'

    site_ids = fields.Many2many('construction.site')
    reason = fields.Text(required=True)

    def action_apply(self):
        self.ensure_one()
        if self.site_ids.filtered(lambda s: s.state == 'done'):
            raise UserError(
                self.env._("A finished site cannot be cancelled."))
        body = Markup("<p><b>%s</b></p><p>%s</p>") % (
            self.env._("Cancellation reason"), self.reason)
        for site in self.site_ids:
            site.message_post(body=body)
        self.site_ids.action_cancel()
