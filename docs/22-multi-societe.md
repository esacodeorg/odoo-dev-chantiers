# 22 · Multi-société

Objectif : chaque chantier appartient à une société, ne s'affiche que dans les sociétés cochées, et ne mélange pas deux sociétés.

Références dans Odoo : `sale/security/ir.access.csv` (ligne `sale_order_comp_rule`), `sale/models/sale_order.py` (`_check_company_auto`, `check_company=True`).

Pour la démonstration : une deuxième société (Akwaba Lomé) avec deux chantiers. L'utilisateur a accès aux deux sociétés.

## 22-1 · La restriction par société

`security/construction_site_security.xml` :

```xml
<record id="access_construction_site_company" model="ir.access">
    <field name="name">construction.site multi-company</field>
    <field name="model_id" ref="model_construction_site"/>
    <field name="operation">crud</field>
    <field name="domain">[('company_id', 'in', company_ids)]</field>
</record>
```

- Pas de `group_id` : c'est une **restriction**, appliquée à tout le monde, administrateur compris.
- `company_ids` : les sociétés cochées dans le sélecteur de sociétés (en haut à droite).
- Dans la vue liste, la colonne Société : `groups="base.group_multi_company"` (visible seulement s'il y a plusieurs sociétés), `optional="show"`.

## 22-2 · check_company

`models/construction_site.py` :

```python
_check_company_auto = True

partner_id = fields.Many2one(
    'res.partner', string='Customer', tracking=True,
    check_company=True,
)
company_id = fields.Many2one(
    'res.company', string='Company', required=True, index=True,
    default=lambda self: self.env.company,
)
```

- Les propositions du champ Client sont filtrées : clients de la société du chantier, ou sans société (partagés).
- À l'enregistrement, Odoo refuse les mélanges : « Oups ! Des incohérences entre sociétés ont été détectées ».
- `required=True` : un chantier sans société serait caché par la restriction.

Python modifié : redémarrer, puis mettre à niveau.

## 22-3 · Ce que voit l'utilisateur

Fiche utilisateur : Sociétés (accès) et Société par défaut (cochée à la connexion).

- Avec sa société par défaut seule, il ne voit que ses chantiers de cette société.
- Avec les deux sociétés : ses chantiers des deux. L'autorisation (vidéo 21) et la restriction s'appliquent ensemble.
- Un nouveau chantier prend la société active, et sa devise.

Les étiquettes n'ont pas de `company_id` : elles sont partagées par toutes les sociétés.

## Traductions

Aucun nouveau texte : « Company » est déjà traduit « Société », et les messages d'erreur viennent d'Odoo.
