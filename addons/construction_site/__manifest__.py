{
    'name': 'Construction Sites',
    'version': '20.0.1.30.0',
    'summary': 'Track your construction sites',
    'author': 'esacode',
    'website': 'https://www.esacode.org',
    'license': 'LGPL-3',
    'category': 'Services',
    'depends': ['base', 'mail', 'portal', 'website'],  # website : site public (vidéo 29)
    # Vidéo 30 : rangé comme sale, un commentaire par groupe ; Odoo charge de haut en bas
    'data': [
        # sécurité : les groupes d'abord, les droits d'accès les utilisent (vidéo 21)
        'security/construction_site_security.xml',
        'security/ir.access.csv',
        # le rapport avant le modèle d'e-mail qui le joint (vidéos 23 et 24), puis les données
        'report/construction_site_report.xml',
        'data/construction_site_sequence.xml',
        'data/construction_site_cron.xml',
        'data/mail_template_data.xml',
        'data/portal_entry_data.xml',  # carte Chantiers du portail (vidéo 25)
        'data/website_menu_data.xml',  # menu Nos chantiers du site (vidéo 29)
        # l'assistant avant la fiche qui l'ouvre (vidéo 19)
        'wizard/construction_site_cancel_views.xml',
        # les vues : un fichier par modèle
        'views/construction_site_views.xml',
        'views/construction_site_task_views.xml',
        'views/construction_site_dashboard_views.xml',  # action client du tableau de bord (vidéo 27)
        'views/res_partner_views.xml',
        # pages du portail et du site (vidéos 25 et 29)
        'views/construction_site_portal_templates.xml',
        'views/construction_site_website_templates.xml',
        'views/snippets/s_sites_banner.xml',
        # les menus en dernier : ils utilisent les actions définies au-dessus
        'views/construction_site_menus.xml',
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
