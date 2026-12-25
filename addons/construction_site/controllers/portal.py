from odoo import http
from odoo.exceptions import AccessError, MissingError
from odoo.http import request

from odoo.addons.portal.controllers.portal import CustomerPortal


# Vidéo 25 : Mes chantiers et la fiche chantier dans le portail client
class ConstructionSitePortal(CustomerPortal):

    def _prepare_portal_counter_values(self, counter):
        if counter == 'site_count':
            return 'construction.site', [], 'read'
        return super()._prepare_portal_counter_values(counter)

    @http.route('/my/sites', type='http', auth='user', website=True)
    def portal_my_sites(self, **kw):
        values = self._prepare_portal_layout_values()
        values.update({
            'sites': request.env['construction.site'].search([]),
            'page_name': 'site',
        })
        return request.render(
            'construction_site.portal_my_sites', values)

    @http.route('/my/sites/<int:site_id>', type='http',
                auth='public', website=True)
    def portal_my_site(self, site_id, access_token=None,
                       report_type=None, download=False, **kw):
        try:
            site_sudo = self._document_check_access(
                'construction.site', site_id, access_token)
        except (AccessError, MissingError):
            return request.redirect('/my')
        if report_type in ('html', 'pdf', 'text'):
            return self._show_report(
                site_sudo, report_type,
                'construction_site.action_report_construction_site',
                download=download)
        values = self._prepare_portal_layout_values()
        values.update({'site': site_sudo, 'page_name': 'site'})
        return request.render(
            'construction_site.portal_my_site', values)
