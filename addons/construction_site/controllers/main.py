from odoo import http
from odoo.http import request


# Vidéo 25 : premier contrôleur, deux adresses web de test
class ConstructionSiteController(http.Controller):

    @http.route('/construction/hello', type='http', auth='public')
    def hello(self):
        return "Hello from Construction Sites!"

    @http.route('/construction/count', type='http', auth='user')
    def count(self):
        sites = request.env['construction.site'].search([])
        return f"You can see {len(sites)} sites."

    # Vidéo 29 : page publique du site web, les chantiers publiés.
    # sudo() car un visiteur n'a aucun droit sur les chantiers : on filtre
    # donc sur is_published, et le template n'affiche que des champs choisis.
    @http.route('/sites', type='http', auth='public', website=True)
    def sites(self):
        sites = request.env['construction.site'].sudo().search(
            [('is_published', '=', True)])
        return request.render(
            'construction_site.website_sites', {'sites': sites})
