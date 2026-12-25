from werkzeug.exceptions import BadRequest, NotFound

from odoo import http
from odoo.http import request


# Vidéos 26-5 et 26-6 : notre propre API, avec nos adresses et notre format
# type='json2' : corps et réponse en JSON, erreurs en JSON avec leur code HTTP
# auth='bearer' : une clé API (en-tête Authorization), ou à défaut la session du navigateur
class ConstructionSiteApi(http.Controller):

    def _site_data(self, site):
        # notre format : des noms clairs, null plutôt que false
        return {
            'id': site.id,
            'reference': site.reference or None,
            'name': site.name,
            'customer': site.partner_id.name or None,
            'start_date': site.start_date,
            'state': site.state,
            'progress': site.progress,
        }

    @http.route('/api/sites', type='json2', auth='bearer',
                bearer_scope='rpc', methods=['GET'])
    def list_sites(self):
        sites = request.env['construction.site'].search([])
        return [self._site_data(site) for site in sites]

    @http.route('/api/sites/<int:site_id>', type='json2',
                auth='bearer', bearer_scope='rpc', methods=['GET'])
    def get_site(self, site_id):
        site = request.env['construction.site'].browse(site_id).exists()
        if not site:
            raise NotFound(request.env._("Site not found: %s", site_id))
        return self._site_data(site)

    # un seul appel, donc une seule transaction : tout ou rien
    @http.route('/api/sites', type='json2', auth='bearer',
                bearer_scope='rpc', methods=['POST'])
    def create_site(self, name=None, customer=None, start_date=None):
        if not name or not customer:
            raise BadRequest(request.env._(
                "The name and the customer are required."))
        partner = request.env['res.partner'].search(
            [('name', 'ilike', customer)], limit=1)
        if not partner:
            raise NotFound(request.env._(
                "Customer not found: %s", customer))
        vals = {'name': name, 'partner_id': partner.id}
        if start_date:
            vals['start_date'] = start_date
        site = request.env['construction.site'].create(vals)
        return request.make_json_response(
            self._site_data(site), status=201)
