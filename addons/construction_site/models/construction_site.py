import logging

from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

# Vidéo 31 : un logger par fichier, comme dans Odoo (crm/models/crm_lead.py)
_logger = logging.getLogger(__name__)


class ConstructionSite(models.Model):
    _name = 'construction.site'
    # Vidéo 14 : le chatter (suivi, activités, messages)
    # website.published.mixin : champ is_published, pour publier sur le site (vidéo 29)
    _inherit = [
        'portal.mixin', 'mail.thread', 'mail.activity.mixin',
        'website.published.mixin',
    ]
    _description = 'Construction Site'
    # Vidéo 22 : Odoo vérifie que les champs check_company sont de la même société que le chantier
    _check_company_auto = True

    name = fields.Char(string='Site Name', required=True)
    # Vidéo 11 : référence automatique (séquence dans data/), tirée dans create depuis la vidéo 12
    reference = fields.Char(string='Reference', copy=False, readonly=True)
    # Vidéo 08 : le client est un contact (Many2one vers res.partner)
    partner_id = fields.Many2one(
        'res.partner', string='Customer', tracking=True,
        check_company=True,  # vidéo 22 : seulement les clients de la société (ou partagés)
    )
    start_date = fields.Date(string='Start Date', default=fields.Date.today)
    # Vidéo 17 : un responsable interne, l'utilisateur connecté par défaut
    user_id = fields.Many2one(
        'res.users', string='Site Manager', tracking=True,
        default=lambda self: self.env.user,
        domain=[('share', '=', False)],
    )
    state = fields.Selection(
        [
            ('todo', 'To Start'),
            ('in_progress', 'In Progress'),
            ('done', 'Done'),
            ('cancel', 'Cancelled'),  # Vidéo 18
        ],
        string='Status',
        default='todo',
        tracking=True,
    )
    # Vidéo 17 : priorité affichée en étoiles (widget priority)
    priority = fields.Selection(
        [('0', 'Normal'), ('1', 'High')],
        string='Priority', default='0',
    )
    description = fields.Text(string='Description')

    # Vidéo 07 : types de champs
    # Étape 34 : renommé (anciennement surface) ; la colonne est renommée par
    # migrations/20.0.1.30.0/pre-rename_surface.py, sans perte de données
    area = fields.Float(string='Area (m²)', digits=(10, 2))
    floor_count = fields.Integer(string='Number of Floors', default=1)
    is_public = fields.Boolean(string='Public Contract')
    photo = fields.Image(string='Photo', max_width=1024, max_height=1024)

    # Montant avec devise : la devise suit la société (champ lié)
    # Vidéo 22 : obligatoire, sinon la restriction multi-société cacherait le chantier à tout le monde
    company_id = fields.Many2one(
        'res.company', string='Company', required=True, index=True,
        default=lambda self: self.env.company,
    )
    currency_id = fields.Many2one(related='company_id.currency_id', string='Currency')
    budget = fields.Monetary(string='Budget', currency_field='currency_id', tracking=True)

    # Vidéo 08 : les tâches (One2many) et les étiquettes (Many2many)
    task_ids = fields.One2many('construction.site.task', 'site_id', string='Tasks')
    tag_ids = fields.Many2many('construction.site.tag', string='Tags')

    # Vidéo 10 : champs calculés (progress est stocké pour pouvoir trier)
    # Vidéo 12 : une méthode par champ (Odoo déconseille de mélanger stocké et non stocké)
    task_count = fields.Integer(string='Task Count', compute='_compute_task_count')
    progress = fields.Float(string='Progress', compute='_compute_progress', store=True)

    @api.depends('task_ids')
    def _compute_task_count(self):
        # Vidéo 33 : une seule requête pour tous les chantiers, comme project (project_project.py)
        data = self.env['construction.site.task']._read_group(
            [('site_id', 'in', self.ids)], ['site_id'], ['__count'])
        counts = dict(data)
        for site in self:
            site.task_count = counts.get(site, 0)

    # Vidéo 17 : bouton intelligent, les tâches de ce chantier
    def action_view_tasks(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'construction.site.task',
            'view_mode': 'list,form',
            'domain': [('site_id', '=', self.id)],
            'context': {'default_site_id': self.id},
            # en dernier : sinon l'extracteur lit le domaine comme un texte
            'name': self.env._("Tasks"),
        }

    @api.depends('task_ids.is_done')
    def _compute_progress(self):
        for site in self:
            done = len(site.task_ids.filtered('is_done'))
            total = len(site.task_ids)
            site.progress = 100 * done / total if total else 0

    # Vidéo 10 : avertissement pendant la saisie
    @api.onchange('start_date')
    def _onchange_start_date(self):
        if self.start_date and self.start_date < fields.Date.today():
            return {
                'warning': {
                    'title': self.env._("Start date in the past"),
                    'message': self.env._("This site starts before today. Check the date."),
                }
            }

    # Vidéo 10 : nom affiché, « Villa Cocody (Mme Kouassi) »
    # Vidéo 25 : adresse de la fiche dans le portail (portal.mixin)
    def _compute_access_url(self):
        super()._compute_access_url()
        for site in self:
            site.access_url = f'/my/sites/{site.id}'

    # Vidéo 25 : nom du PDF téléchargé depuis le portail
    def _get_report_base_filename(self):
        self.ensure_one()
        return self.name

    @api.depends('name', 'partner_id.name')
    def _compute_display_name(self):
        for site in self:
            site.display_name = f"{site.name} ({site.partner_id.name})" if site.partner_id else site.name

    # Vidéo 11 : contraintes
    _check_budget_positive = models.Constraint(
        'CHECK(budget >= 0)',
        "The budget cannot be negative.",
    )

    @api.constrains('state', 'task_ids')
    def _check_tasks_done(self):
        for site in self:
            if site.state == 'done' and site.task_ids.filtered(lambda task: not task.is_done):
                raise ValidationError(self.env._("All tasks must be done before closing the site."))

    # Vidéo 11 : un chantier démarré ne peut pas être supprimé
    @api.ondelete(at_uninstall=False)
    def _unlink_except_started(self):
        for site in self:
            if site.state != 'todo':
                raise UserError(self.env._("You cannot delete a site that has already started."))

    # Vidéo 12 : surcharger create et write
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('reference'):
                vals['reference'] = self.env['ir.sequence'].next_by_code('construction.site')
        # Vidéo 14 : une activité « visite du chantier » à chaque création
        sites = super().create(vals_list)
        for site in sites:
            site.activity_schedule(
                'mail.mail_activity_data_todo',
                date_deadline=fields.Date.add(fields.Date.today(), days=7),
                summary=self.env._("Plan the site visit"),
            )
        return sites

    def write(self, vals):
        if 'partner_id' in vals and any(site.state == 'done' for site in self):
            raise UserError(self.env._("You cannot change the customer of a finished site."))
        res = super().write(vals)
        # Vidéo 14 : une note dans le chatter quand le chantier est terminé
        if vals.get('state') == 'done':
            for site in self:
                site.message_post(body=self.env._("The site is finished."))
        return res

    # Vidéo 20 : appelée chaque jour par la tâche planifiée (data/construction_site_cron.xml)
    @api.model
    def _cron_remind_late_sites(self):
        sites = self.search([
            ('state', '=', 'todo'),
            ('start_date', '<', fields.Date.today()),
            ('activity_ids', '=', False),
        ])
        for site in sites:
            site.activity_schedule(
                'construction_site.mail_activity_type_start')

    # Vidéo 18 : boutons de l'en-tête (un write : suivi et contraintes)
    def action_start(self):
        for site in self:
            if not site.partner_id:
                raise UserError(self.env._("Choose a customer first."))
            # Vidéo 31 : une ligne INFO dans le journal (en anglais, les valeurs en arguments)
            _logger.info("Site %s started by %s",
                         site.name, self.env.user.name)
        self.write({'state': 'in_progress'})

    def action_done(self):
        self.write({'state': 'done'})
        # Vidéo 24 : prévient le client par e-mail
        template = self.env.ref(
            'construction_site.mail_template_site_done')
        for site in self:
            site.message_post_with_source(
                template, subtype_xmlid='mail.mt_comment')

    def action_cancel(self):
        self.write({'state': 'cancel'})

    def action_reset(self):
        self.write({'state': 'todo'})

    # Vidéo 24 : ouvre la fenêtre d'envoi d'Odoo avec notre modèle d'e-mail
    def action_send_email(self):
        self.ensure_one()
        template = self.env.ref(
            'construction_site.mail_template_site_sheet')
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'mail.compose.message',
            'view_mode': 'form',
            'views': [(False, 'form')],
            'target': 'new',
            'context': {
                'default_model': 'construction.site',
                'default_res_ids': self.ids,
                'default_template_id': template.id,
                'default_composition_mode': 'comment',
            },
        }
