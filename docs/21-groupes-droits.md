# 21 · Sécurité : groupes et droits d'accès

Objectif : deux profils, « Utilisateur : ses chantiers » et « Administrateur ». L'utilisateur ne voit que ses chantiers et ne supprime rien.

Références dans Odoo : `sales_team/security/sales_team_security.xml` (privilège et groupes), `sale/security/ir.access.csv` (autorisations avec domaine), `project/security/project_security.xml` (`ir.access` en XML).

## Ce qui change dans Odoo 20

Les droits d'accès (`ir.model.access`) et les règles d'enregistrement (`ir.rule`) sont réunis dans un seul modèle : `ir.access`.

- Une ligne **avec groupe** est une **autorisation** : opérations (`c` créer, `r` lire, `u` mettre à jour, `d` supprimer) et, au besoin, un domaine.
- Une ligne **sans groupe** est une **restriction**, valable pour tout le monde.
- Les autorisations de plusieurs groupes s'additionnent ; les restrictions s'appliquent toujours.

## 21-1 · Les groupes

`security/construction_site_security.xml` :

- `res.groups.privilege` « Construction » (catégorie Services) : le bloc « Chantiers » de la fiche utilisateur. `placeholder` : le libellé quand l'utilisateur n'a aucun groupe.
- `group_construction_user` « User: Own Sites », qui inclut `base.group_user`.
- `group_construction_manager` « Administrator », qui inclut le groupe utilisateur ; `user_ids` y ajoute l'administrateur.

Dans le manifeste, ce fichier est chargé **avant** `ir.access.csv`, qui utilise ses groupes.

Paramètres › Utilisateurs & Sociétés › Utilisateurs › onglet Droits d'accès › Services › Chantiers.

## 21-2 · Les autorisations

`security/ir.access.csv` (lignes simples) :

```csv
id,name,model_id,group_id/id,operation,domain
access_construction_site_manager,construction.site manager,construction.site,group_construction_manager,crud,
access_construction_site_tag_user,construction.site.tag user,construction.site.tag,group_construction_user,r,
access_construction_site_tag_manager,construction.site.tag manager,construction.site.tag,group_construction_manager,crud,
access_construction_site_cancel_user,construction.site.cancel user,construction.site.cancel,group_construction_user,cru,
```

Les lignes avec domaine vont en XML, où l'on peut couper les lignes :

```xml
<record id="access_construction_site_user" model="ir.access">
    <field name="name">construction.site user</field>
    <field name="model_id" ref="model_construction_site"/>
    <field name="group_id" ref="group_construction_user"/>
    <field name="operation">cru</field>
    <field name="domain">[
        '|', ('user_id', '=', user.id), ('user_id', '=', False),
    ]</field>
</record>
```

- Même identifiant que l'ancienne ligne du CSV : l'enregistrement est mis à jour, pas recréé.
- Tâches : `[('site_id', 'access', 'write')]`. L'opérateur `access` (Odoo 20) reprend les droits du chantier.
- Contrôle : Paramètres › Technique › Sécurité › Droits d'accès (mode développeur), filtre Modèle = Chantier.

## 21-3 · Vérifier avec un utilisateur

Connexion avec l'utilisateur de démonstration (`demo` / `demo`, à ne jamais garder en production), membre de « Utilisateur : ses chantiers » :

- seuls ses chantiers et ceux sans responsable apparaissent ;
- « Supprimer » n'est pas proposé dans le menu Actions ;
- impossible de créer une étiquette ;
- l'adresse d'un autre chantier affiche « Erreur d'accès » : le contrôle est fait par le serveur.

## Traductions

Chantiers (privilège), Non, Utilisateur : ses chantiers, Administrateur. Les messages d'erreur d'accès viennent d'Odoo et sont déjà traduits.
