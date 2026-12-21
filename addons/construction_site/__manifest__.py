{
    'name': 'Construction Sites',
    'version': '20.0.1.8.0',
    'summary': 'Track your construction sites',
    'author': 'esacode',
    'license': 'LGPL-3',
    'category': 'Services',
    'depends': ['base'],
    'data': [
        'security/ir.access.csv',
        'data/construction_site_sequence.xml',
        'views/construction_site_views.xml',
        'views/res_partner_views.xml',
    ],
    'application': True,
}
