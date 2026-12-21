# 07 · Types de champs, Monetary et champ lié

Objectif : donner à chaque information le bon type, et afficher le budget dans la devise de la société.

## Les familles de champs

| Famille | Types | Exemple dans le module |
|---|---|---|
| Texte | `Char`, `Text`, `Html` | `name`, `description` |
| Nombres | `Integer`, `Float`, `Monetary` | `floor_count`, `surface`, `budget` |
| Oui / non | `Boolean` | `is_public` |
| Dates | `Date`, `Datetime` | `start_date` |
| Choix | `Selection` | `state` |
| Fichiers | `Image`, `Binary` | `photo` |

## Le code ajouté (`models/construction_site.py`)

```python
surface = fields.Float(string='Surface (m²)', digits=(10, 2))
floor_count = fields.Integer(string='Nombre de niveaux', default=1)
is_public = fields.Boolean(string='Marché public')
photo = fields.Image(string='Photo', max_width=1024, max_height=1024)

company_id = fields.Many2one('res.company', string='Société', default=lambda self: self.env.company)
currency_id = fields.Many2one(related='company_id.currency_id', string='Devise')
budget = fields.Monetary(string='Budget', currency_field='currency_id')
```

- `digits=(10, 2)` : 10 chiffres au total, dont 2 après la virgule.
- `Image` : redimensionnée à 1024 px au maximum.
- `Monetary` : affiche le symbole et arrondit selon la devise ; il a besoin d'un champ devise (`currency_field`).
- `related` : un raccourci vers la valeur d'un autre enregistrement. Par défaut : en lecture seule, non stocké, non copié. Si la devise de la société change, tous ses chantiers suivent.
- `Many2one` : présenté ici, détaillé à la vidéo 08.

## La vue

- Fiche : `<field name="photo" widget="image" class="oe_avatar"/>`, `<field name="is_public" widget="boolean_toggle"/>`, onglet Budget avec budget, devise, société, surface, niveaux.
- Liste : `surface`, puis `<field name="currency_id" column_invisible="True"/>` pour que chaque montant affiche son symbole.

## Appliquer

Nouveaux champs = nouvelles colonnes : Apps → `construction` → ⋮ → **Mettre à niveau** (ou `docker compose exec odoo odoo -d chantiers -u construction_site --stop-after-init`). Version `20.0.1.2.0`.

## Les chantiers existants passent en dollars ?

Les chantiers créés avant le champ `company_id` reçoivent, à la mise à niveau, la première société de la base (souvent `YourCompany`, en USD) : leur budget s'affiche alors en dollars. Sur chaque fiche, choisir la bonne société dans **Company** : la devise suit aussitôt. Les nouveaux chantiers prennent directement la société de l'utilisateur.

## Changer le type d'un champ existant

`budget` passe de `Float` (colonne `double precision`) à `Monetary` (colonne `numeric`) : à la mise à niveau, Odoo convertit la colonne et garde les valeurs. Sur une vraie base, changer un type n'est jamais anodin : sauvegarde, puis essai sur une copie.

## Devise FCFA

La devise vient de la société (Paramètres → Sociétés). Une société qui a déjà des écritures comptables ne peut plus changer de devise : choisir XOF (ou XAF) dès la création de la base.
