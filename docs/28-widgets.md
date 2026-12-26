# 28 · Widgets de champ : l'immeuble des niveaux

Objectif : afficher le nombre de niveaux d'un chantier comme un petit immeuble (un bloc par niveau), le modifier d'un clic dans la fiche, et le montrer dans la liste avec une option.

Références dans Odoo : `web/static/src/views/fields/` (un dossier par widget), `badge/badge_field.js` et `.xml` (affichage), `priority/priority_field.js` et `.xml` (modification).

## 28-1 · Un widget, c'est quoi ?

- Un widget, c'est la façon d'afficher un champ : `badge`, `progressbar`, `many2many_tags`, `priority`, `boolean_toggle`… Le même champ, avec un autre widget, s'affiche autrement.
- Un widget est un composant OWL. Ses props : `standardFieldProps` (`record`, `name`, `readonly`), plus ses propres options.
- Lire la valeur : `this.props.record.data[this.props.name]`. La changer : `this.props.record.update({ [this.props.name]: valeur })` (le formulaire passe en modifié).
- Un objet décrit le widget : `component`, `displayName`, `supportedTypes`, `extractProps` (options de la vue → props). Il est enregistré avec `registry.category("fields").add("nom", objet)` ; c'est ce nom qu'on écrit dans `widget="nom"`.

## 28-2 · Notre widget

- `static/src/floor_field/` : `floor_field.js` (classe `FloorField`, `supportedTypes: ["integer"]`, nom `floors`), `floor_field.xml` (toit, puis `t-foreach` sur les niveaux), `floor_field.scss`.
- Les assets prennent déjà `construction_site/static/src/**/*` : le SCSS est chargé sans toucher au manifeste. Tout le style est rangé sous `.o_floor_field`.
- Dans la fiche : `<field name="floor_count" widget="floors"/>`. Traduction : `Floors` → `Niveaux` (`#. odoo-javascript`).

## 28-3 · Modifier, et une option

- `change(step)` : `record.update` avec la nouvelle valeur, jamais sous zéro ; boutons `-` et `+` dans un `t-if="!this.props.readonly"`.
- Option `max_floors` : prop `maxFloors: t.number().optional(10)`, lue par `extractProps: ({ options }) => ({ maxFloors: options.max_floors })`.
- Dans la liste : `<field name="floor_count" widget="floors" options="{'max_floors': 5}"/>`. Le champ y est en lecture seule : pas de bouton.
- Après un clic, la valeur est en mémoire ; quitter la fiche l'enregistre, « Ignorer tous les changements » l'annule.
