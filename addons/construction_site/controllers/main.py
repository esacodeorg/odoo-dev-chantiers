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
