# 20 · Automatiser : actions serveur, tâches planifiées, règles d'automatisation

Objectif : démarrer plusieurs chantiers depuis la liste, relancer chaque jour les chantiers en retard, puis automatiser sans code (règle et webhook).

Références dans Odoo : `sale/views/sale_order_views.xml` (« Confirm Orders », `ir.actions.server`), `crm/data/ir_cron_data.xml` (`ir.cron`), module `base_automation` (« Règles d'automatisation », Community).

## 20-1 · Action serveur

`views/construction_site_views.xml` :

```xml
<record id="construction_site_action_start" model="ir.actions.server">
    <field name="name">Start Sites</field>
    <field name="model_id" ref="model_construction_site"/>
    <field name="binding_model_id" ref="model_construction_site"/>
    <field name="binding_view_types">list</field>
    <field name="state">code</field>
    <field name="code">records.action_start()</field>
</record>
```

- `binding_model_id` + `binding_view_types` : l'action apparaît dans le menu Actions de la liste.
- `records` : les chantiers cochés. On réutilise la méthode du bouton Démarrer, avec sa vérification du client.
- Une seule transaction : si un chantier est refusé, aucun n'est modifié.

## 20-2 · Tâche planifiée

`models/construction_site.py` :

```python
@api.model
def _cron_remind_late_sites(self):
    sites = self.search([
        ('state', '=', 'todo'),
        ('start_date', '<', fields.Date.today()),
        ('activity_ids', '=', False),
    ])
    for site in sites:
        site.activity_schedule(
            'construction_site.mail_activity_type_start')
```

`data/construction_site_cron.xml` (dans `<data noupdate="1">`) : un type d'activité `Start the site` (icône `play_arrow`), et la tâche :

```xml
<record id="ir_cron_construction_site_remind" model="ir.cron">
    <field name="name">Construction: Remind Late Sites</field>
    <field name="model_id" ref="model_construction_site"/>
    <field name="user_id" ref="base.user_admin"/>
    <field name="state">code</field>
    <field name="code">model._cron_remind_late_sites()</field>
    <field name="interval_number">1</field>
    <field name="interval_type">days</field>
</record>
```

- `noupdate="1"` : une mise à niveau n'écrase pas les réglages modifiés par l'administrateur.
- Une tâche planifiée tourne sans langue : un texte écrit dans le code sortirait en anglais. Le nom d'un type d'activité, lui, se traduit.
- Odoo 20 utilise des icônes Material (`play_arrow`, `check`…), plus les `fa-*`.
- Pour tester sans attendre : Paramètres › Technique › Actions planifiées › Exécuter manuellement (mode développeur).

## 20-3 · Règles d'automatisation et webhook (sans code)

Installer « Règles d'automatisation » (`base_automation`) depuis Apps, puis Paramètres › Technique › Règles d'automatisation.

- Règle « Chantier urgent : planifier une visite » : déclencheur « L'étiquette est ajoutée » (Urgent), action « Créer une activité ».
- Règle « Démarrer depuis le terrain » : déclencheur « Sur webhook », action « Exécuter le code » `record.action_start()`.

```bash
curl -X POST \
  http://localhost:8069/web/hook/<identifiant-secret> \
  -H "X-Odoo-Database: <base>" \
  -H "Content-Type: application/json" \
  -d '{"_model": "construction.site", "_id": 11}'
```

- `X-Odoo-Database` : nécessaire quand plusieurs bases tournent sur le serveur.
- Le webhook s'exécute en « Public user » : l'URL est la seule protection. Si elle fuit, « Renouveler ».

## Traductions

Démarrer les chantiers, Démarrer le chantier, Chantiers : relancer les chantiers en retard.
