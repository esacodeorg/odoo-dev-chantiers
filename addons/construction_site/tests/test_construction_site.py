# Vidéo 32 : tests automatiques, comme dans Odoo (calendar/tests/test_res_users_calendars.py)
# Lancer sur une base à part :
#   docker compose run --rm odoo odoo -d chantiers_test -i construction_site --test-tags /construction_site
# Un seul test : --test-tags /construction_site:TestConstructionSite.test_progress
from odoo.exceptions import UserError, ValidationError
from odoo.tests import TransactionCase, tagged


# post_install : le test tourne une fois tous les modules installés
@tagged('post_install', '-at_install')
class TestConstructionSite(TransactionCase):

    # Les données, préparées une fois pour tous les tests (annulées à la fin)
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env['res.partner'].create({
            'name': 'Test Customer',
        })
        cls.site = cls.env['construction.site'].create({
            'name': 'Test Site',
            'partner_id': cls.partner.id,
        })

    def test_start_site(self):
        self.site.action_start()
        self.assertEqual(self.site.state, 'in_progress')

    # Une erreur attendue : sans client, Démarrer doit refuser
    def test_start_without_customer(self):
        self.site.partner_id = False
        with self.assertRaises(UserError):
            self.site.action_start()

    # Un calcul : une tâche faite sur deux, l'avancement vaut 50
    def test_progress(self):
        Task = self.env['construction.site.task']
        Task.create({'name': 'Walls', 'site_id': self.site.id,
                     'is_done': True})
        Task.create({'name': 'Roof', 'site_id': self.site.id})
        self.assertEqual(self.site.progress, 50)

    # Une contrainte : pas de chantier terminé avec une tâche à faire
    def test_done_requires_tasks(self):
        self.env['construction.site.task'].create({
            'name': 'Roof', 'site_id': self.site.id,
        })
        with self.assertRaises(ValidationError):
            self.site.action_done()
