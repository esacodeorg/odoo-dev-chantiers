{
    'name': 'Construction Sites',
    'version': '20.0.1.25.0',
    'summary': 'Track your construction sites',
    'author': 'esacode',
    'license': 'LGPL-3',
    'category': 'Services',
    'depends': ['base', 'mail', 'portal', 'website'],  # website : site public (vidéo 29)
    'data': [
        'security/construction_site_security.xml',  # avant les accès qui utilisent ses groupes (vidéo 21)
        'security/ir.access.csv',
        'data/construction_site_sequence.xml',
        'data/construction_site_cron.xml',
        'wizard/construction_site_cancel_views.xml',  # avant la vue qui l'utilise (vidéo 19)
        'report/construction_site_report.xml',  # avant la vue : son bouton Imprimer l'utilise (vidéo 23)
        'data/mail_template_data.xml',  # après le rapport, qu'il joint (vidéo 24)
        'data/portal_entry_data.xml',  # carte Chantiers du portail (vidéo 25)
        'data/website_menu_data.xml',  # menu Nos chantiers du site (vidéo 29)
        'views/construction_site_views.xml',
        'views/res_partner_views.xml',
        'views/construction_site_portal_templates.xml',  # pages du portail (vidéo 25)
        'views/construction_site_dashboard.xml',  # action client et menu du tableau de bord (vidéo 27)
        'views/construction_site_website_templates.xml',  # page /sites et pied de page (vidéo 29)
        'views/snippets/s_sites_banner.xml',  # notre bloc de construction (vidéo 29)
    ],
    # fichiers JavaScript, templates OWL et styles (vidéos 27 et 28) ;
    # depuis la vidéo 29 : le back-office et le site public ont chacun leur paquet
    'assets': {
        'web.assets_backend': [
            'construction_site/static/src/site_dashboard/*',
            'construction_site/static/src/floor_field/*',
        ],
        'web.assets_frontend': [
            'construction_site/static/src/website/*',
        ],
    },
    'application': True,
}
