# 03 · Ta première base

Odoo est installé (vidéo 02). On crée une base, on la remplit de données de démonstration et on installe une première application.

## Une base, c'est quoi ?

Une base de données, c'est une entreprise dans Odoo : ses clients, ses produits, ses factures. Un seul serveur Odoo peut héberger plusieurs bases, bien séparées : une pour s'entraîner, une par client.

## Créer la base

Ouvrir http://localhost:8069. Sans base existante, Odoo affiche le formulaire de création.

| Champ | Valeur conseillée | Pourquoi |
|---|---|---|
| Master Password | celui proposé par Odoo | protège la gestion des bases (créer, sauvegarder, supprimer) : **le noter** |
| Database Name | `chantiers` | le nom de la base |
| Email / Password | au choix | tes identifiants de connexion |
| Language | Français | langue de l'interface |
| Country | ton pays | monnaie et plan comptable |
| Demo Data | ☑ coché | des clients, produits et devis fictifs pour s'entraîner |

Compter une à deux minutes. Odoo se connecte ensuite tout seul et ouvre l'écran **Apps**.

> Les données de démonstration servent à apprendre et à tester. **Jamais** sur une base de production : elles ne se retirent pas proprement.

## Installer une application

Odoo n'installe que ce dont tu as besoin : chaque application est un **module**.

**Apps** → carte **Sales** (Ventes) → **Activer**.

Le menu affiche ensuite **Ventes**, mais aussi **Facturation** : Ventes s'appuie sur des modules existants (facturation, produits, contacts, discussion) au lieu de tout refaire. C'est la force d'Odoo, et c'est exactement ce que fera notre module `construction_site`.

**Ventes → Devis** : les devis de démonstration sont là, prêts à être ouverts et modifiés.

## Questions fréquentes

**Désinstaller une application ?** Apps → ⋮ sur la carte → Désinstaller. Ses données sont supprimées avec elle : sans risque sur une base d'entraînement.

**Tout est gratuit ?** Les cartes avec **Activer** font partie d'Odoo 20 Community (libre, gratuit). Celles marquées **Mettre à niveau** appartiennent à Odoo Enterprise (payant). Pour apprendre à développer, Community suffit.

**Recommencer de zéro ?** Gestion des bases (http://localhost:8069/web/database/manager) → supprimer la base avec le mot de passe maître, puis en créer une nouvelle.
