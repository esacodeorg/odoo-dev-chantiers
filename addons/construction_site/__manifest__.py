{
    'name': 'Construction Sites',
    'version': '20.0.1.12.0',
    'summary': 'Track your construction sites',
    'author': 'esacode',
    'license': 'LGPL-3',
    'category': 'Services',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.access.csv',
        'data/construction_site_sequence.xml',
        'views/construction_site_views.xml',
        'views/res_partner_views.xml',
    ],
    'application': True,
}
