# 06 · Droits d'accès, vues et menu

Objectif : rendre le modèle `construction.site` utilisable, avec des droits, une liste, une fiche et un menu.

## Où mettre son module

```
odoo-dev-chantiers/
├── docker-compose.yml   ./addons:/mnt/extra-addons  (volume)
├── config/odoo.conf     addons_path = /mnt/extra-addons
└── addons/
    └── construction_site/
```

Le volume relie `./addons` (ton ordinateur) à `/mnt/extra-addons` (le conteneur) ; `addons_path` dit à Odoo d'y chercher les modules. Les deux chemins doivent correspondre : un module placé ailleurs n'est pas trouvé.

## 1. Les droits : `security/ir.access.csv`

```
id,name,model_id,group_id/id,operation,domain
access_construction_site_user,Chantier : utilisateur interne,construction.site,base.group_user,crud,
```

- `model_id` : le nom technique du modèle.
- `operation` : `c` créer, `r` lire, `u` modifier, `d` supprimer.
- `domain` : filtre facultatif sur les enregistrements (vide ici).

Sans aucune ligne, Odoo refuse l'accès, y compris à un compte administrateur : « Vous n'êtes pas autorisé à accéder aux enregistrements 'Chantier' ».

## 2. Les vues : `views/construction_site_views.xml`

- Liste : `<list>`, `decoration-success="state == 'done'"`, `sum="Total"` sur le budget.
- Fiche : barre d'état (`widget="statusbar"`), deux groupes, onglets (`notebook` / `page`).
- Attributs dynamiques (sans `attrs` depuis Odoo 17) :

| Attribut | Exemple | Effet |
|---|---|---|
| `required` | `customer required="state != 'todo'"` | client obligatoire dès que le chantier démarre |
| `readonly` | `budget readonly="state == 'done'"` | budget non modifiable depuis la fiche une fois terminé |
| `invisible` | bandeau `invisible="state != 'done'"` | bandeau affiché seulement si terminé |

Ces attributs agissent sur l'interface ; une contrainte côté serveur se fait en Python (vidéo sur la logique métier).

## 3. Action et menus

L'action (`ir.actions.act_window`) ouvre le modèle en `list,form`. Le menu racine porte l'icône (`web_icon="construction_site,static/description/icon.png"`), le sous-menu appelle l'action. L'action doit être déclarée avant le menu qui l'utilise.

Manifeste : `'data': ['security/ir.access.csv', 'views/construction_site_views.xml']`, droits d'abord. Nouveau champ `description = fields.Text(...)`, version `20.0.1.1.0`.

## 4. Appliquer, pas à pas

- Python modifié : Odoo redémarre seul (`dev_mode = reload` dans `odoo.conf`).
- Nouveau champ (nouvelle colonne), XML et CSV : appliqués à la base par la **mise à niveau** du module.

1. **Mode développeur** : menu → Paramètres → tout en bas, *Outils développeur* → **Activer le mode développeur**. Une icône d'insecte apparaît, l'adresse contient `?debug=1`.
2. **Mettre à niveau** : menu → Apps → rechercher `construction` → ⋮ sur la carte → **Mettre à niveau**. Pour un module tout juste copié dans `addons`, utiliser d'abord **Mettre à jour la liste des Apps** (mode développeur).
3. **Vérifier** : menu → Chantiers → Nouveau.
4. **Tester** : passer un chantier en *Terminé* (bandeau, budget figé) ; mettre un nouveau chantier *En cours* sans client puis enregistrer (refus, champ en rouge).

En ligne de commande : `docker compose exec odoo odoo -d chantiers -u construction_site --stop-after-init`.

## Si le XML contient une erreur

La mise à niveau est annulée et la base reste intacte. Dans la fenêtre « Oups ! », cliquer sur **Voir les détails techniques** puis descendre **tout en bas** : les dernières lignes donnent le fichier, la ligne et le message.

```
File "/mnt/extra-addons/construction_site/views/construction_site_views.xml", line 42
lxml.etree.XMLSyntaxError: Opening and ending tag mismatch: field line 41 and group, line 42, column 33
```

Lecture : la balise `field` ouverte ligne 41 n'est jamais fermée, Odoo s'en aperçoit ligne 42 en tombant sur `</group>`. Une balise se ferme toujours, soit avec `/>`, soit avec sa balise fermante. Corriger, enregistrer, puis relancer la mise à niveau.
