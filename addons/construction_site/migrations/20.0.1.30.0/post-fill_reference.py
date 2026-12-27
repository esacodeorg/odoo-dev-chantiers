# Étape 34 : après le chargement du module, l'ORM est disponible. On donne
# une référence aux chantiers créés avant la séquence (comme l10n_sa,
# migrations/2.3/post-migrate.py).
from odoo import SUPERUSER_ID, api


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    Site = env['construction.site']
    for site in Site.search([('reference', '=', False)]):
        site.reference = env['ir.sequence'].next_by_code(
            'construction.site')
