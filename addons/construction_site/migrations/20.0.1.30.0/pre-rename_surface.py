# Étape 34 : avant le chargement du module, on renomme la colonne surface en
# area. Sans ce script, Odoo créerait une colonne area vide et supprimerait
# l'ancienne avec ses valeurs.
from odoo.tools import sql


def migrate(cr, version):
    if sql.column_exists(cr, 'construction_site', 'surface'):
        sql.rename_column(cr, 'construction_site', 'surface', 'area')
