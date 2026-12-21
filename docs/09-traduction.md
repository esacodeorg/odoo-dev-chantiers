# 09 · Traduire son module

Objectif : afficher le module en français sans toucher au code.

À partir de cette étape, les libellés du code sont en anglais (`string='Site Name'`), la langue de référence d'Odoo. Le français vient du fichier `i18n/fr.po`.

Référence dans Odoo : le dossier `i18n/` de n'importe quel module standard, par exemple `utm/i18n/` (`utm.pot`, `fr.po`, `de.po`...).

## Le format

```po
#. module: construction_site
#: model:ir.model.fields,field_description:construction_site.field_construction_site__name
msgid "Site Name"
msgstr "Nom du chantier"
```

- `msgid` : le texte d'origine, tel qu'il est écrit dans le code. On n'y touche jamais.
- `msgstr` : la traduction.
- Les lignes `#:` indiquent d'où vient le texte (champ, menu, vue, valeur de sélection).

## 09-1 · Le modèle de traduction (`.pot`)

On ne l'écrit pas à la main : Odoo le génère.

1. Activer le mode développeur.
2. **Paramètres › Traductions › Exporter une traduction**.
3. Langue : **Nouvelle langue (modèle de traduction vierge)**, format **Fichier PO**, type **Module**, application : le module.
4. **Exporter**, puis télécharger `construction_site.pot`.
5. Le ranger dans `addons/construction_site/i18n/`.

Le `.pot` contient tous les textes du module, `msgstr` vides, y compris les champs ajoutés par Odoo (`Created by`, `Last Updated on`...).

## 09-2 · Le fichier français (`fr.po`)

1. Copier `construction_site.pot` en `fr.po`, dans le même dossier.
2. Dans l'en-tête, ajouter la langue : `"Language: fr\n"`.
3. Remplir chaque `msgstr`.
4. **Apps › Mettre à niveau** : un `.po` n'est pas du Python, pas besoin de redémarrer.

Un même texte n'a qu'une traduction : `Done` sert à la case des tâches et à l'état du chantier, il devient `Terminé` aux deux endroits.

La langue doit être installée (**Paramètres › Langues**) et choisie dans les préférences de l'utilisateur.

## Ajouter un champ plus tard

1. Exporter à nouveau le `.pot`.
2. Reporter le nouveau `msgid` dans `fr.po`, avec sa traduction.
3. Mettre à niveau.

Un éditeur comme [Poedit](https://poedit.net/) fusionne automatiquement le nouveau `.pot` dans `fr.po`.

## Si les libellés restent en anglais

- Le dossier s'appelle bien `i18n` et le fichier `fr.po` ?
- La ligne `"Language: fr\n"` est présente ?
- Le module a été mis à niveau après la copie du fichier ?
- L'utilisateur est bien en français (**Préférences › Langue**) ?
