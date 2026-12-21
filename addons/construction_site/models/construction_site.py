from odoo import fields, models


class ConstructionSite(models.Model):
    _name = 'construction.site'
    _description = 'Construction Site'

    name = fields.Char(string='Site Name', required=True)
    # Vidéo 08 : le client est un contact (Many2one vers res.partner)
    partner_id = fields.Many2one('res.partner', string='Customer')
    start_date = fields.Date(string='Start Date', default=fields.Date.today)
    state = fields.Selection(
        [
            ('todo', 'To Start'),
            ('in_progress', 'In Progress'),
            ('done', 'Done'),
        ],
        string='Status',
        default='todo',
    )
    description = fields.Text(string='Description')

    # Vidéo 07 : types de champs
    surface = fields.Float(string='Area (m²)', digits=(10, 2))
    floor_count = fields.Integer(string='Number of Floors', default=1)
    is_public = fields.Boolean(string='Public Contract')
    photo = fields.Image(string='Photo', max_width=1024, max_height=1024)

    # Montant avec devise : la devise suit la société (champ lié)
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)
    currency_id = fields.Many2one(related='company_id.currency_id', string='Currency')
    budget = fields.Monetary(string='Budget', currency_field='currency_id')

    # Vidéo 08 : les tâches (One2many) et les étiquettes (Many2many)
    task_ids = fields.One2many('construction.site.task', 'site_id', string='Tasks')
    tag_ids = fields.Many2many('construction.site.tag', string='Tags')
