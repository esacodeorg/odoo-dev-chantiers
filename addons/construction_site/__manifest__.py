{
    'name': 'Construction Sites',
    'version': '20.0.1.18.0',
    'summary': 'Track your construction sites',
    'author': 'esacode',
    'license': 'LGPL-3',
    'category': 'Services',
    'depends': ['base', 'mail'],
    'data': [
        'security/construction_site_security.xml',  # avant les accès qui utilisent ses groupes (vidéo 21)
        'security/ir.access.csv',
        'data/construction_site_sequence.xml',
        'data/construction_site_cron.xml',
        'wizard/construction_site_cancel_views.xml',  # avant la vue qui l'utilise (vidéo 19)
        'report/construction_site_report.xml',  # avant la vue : son bouton Imprimer l'utilise (vidéo 23)
        'views/construction_site_views.xml',
        'views/res_partner_views.xml',
    ],
    'application': True,
}
