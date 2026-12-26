# 27 · OWL : notre premier composant

Objectif : un tableau de bord des chantiers dans l'interface d'Odoo, écrit en JavaScript avec OWL : le nombre de chantiers par état, et un clic qui ouvre la liste.

Références dans Odoo : `printer/static/src/client_actions/reset_cached_printers.js` et `.xml` (une action client complète), `printer/views/printer_views.xml` (`ir.actions.client`), `web/static/src/core/orm_plugin.js` (le service `orm`).

## 27-1 · OWL, c'est quoi ?

- Les vues (liste, formulaire, kanban) sont décrites en XML ; Odoo les dessine. Certains écrans, comme Discussion, sont des **actions client** : Odoo affiche un composant OWL.
- Un composant = une **classe JavaScript** (la logique) + un **template XML** (l'affichage), dans `static/src/`.
- Le navigateur reçoit ces fichiers par les **assets**, déclarés dans le manifeste : `web.assets_backend` pour l'interface.
- L'action `ir.actions.client` a un champ `tag` : le nom sous lequel le composant est enregistré dans `registry.category("actions")`.

**Piège des versions.** Odoo 20 utilise OWL 3 (`3.0.0-beta.2`). Les tutos OWL 2 (Odoo 17 à 19) écrivent `useState` et `static props` : en OWL 3, c'est `proxy()` et `props = useProps(...)`. Odoo 20 est en transition : `useService("orm")` fonctionne (et reste majoritaire), `usePlugin(ORM)` apparaît (ex. `purchase/static/src/views/purchase_dashboard.js`). Toujours lire le code d'Odoo de sa version.

## 27-2 · Le premier composant

`static/src/site_dashboard/site_dashboard.js` :

```js
export class SiteDashboard extends Component {
    static template = "construction_site.SiteDashboard";
    props = useProps(standardActionServiceProps);
}

registry.category("actions").add(
    "construction_site.dashboard", SiteDashboard);
```

- `site_dashboard.xml` : `<t t-name="construction_site.SiteDashboard">`, le même nom que `static template`.
- `views/construction_site_dashboard.xml` : l'action `ir.actions.client` avec `tag` = `construction_site.dashboard`, et un `menuitem` avec `sequence="1"` (l'application s'ouvre dessus).
- Manifeste : le fichier dans `data`, et `'assets': {'web.assets_backend': ['construction_site/static/src/**/*']}`.
- Traductions : un texte de template a la référence `#. odoo-javascript` + `#: code:addons/construction_site/static/src/site_dashboard/site_dashboard.xml:0`.

Règle : manifeste modifié → redémarrer, puis Mettre à niveau. Un fichier JS ou XML **déjà déclaré** dans les assets : recharger la page suffit. Les traductions demandent toujours la mise à niveau et le redémarrage (Odoo garde les traductions du code en mémoire).

## 27-3 · Des données et des clics

```js
setup() {
    this.orm = useService("orm");
    this.action = useService("action");
    this.state = proxy({ cards: [] });
    onWillStart(() => this.loadCards());
}
```

- `formattedReadGroup("construction.site", [], ["state"], ["__count"])` : un groupe par état, avec `__count`. `readGroup` n'existe plus dans Odoo 20.
- `proxy` : un état réactif, l'écran se redessine quand il change. `onWillStart` : chargé avant le premier affichage (et à chaque retour par le fil d'Ariane).
- Libellés avec `_t("To Start")`… : les termes existent déjà dans le `.po` ; on ajoute `#. odoo-javascript` et la référence du fichier `.js`.
- Le clic : `this.action.doAction({type: "ir.actions.act_window", res_model: "construction.site", views: [[false, "list"], [false, "form"]], domain: [["state", "=", card.state]]})`.
- Le template : `t-foreach="this.state.cards"`, `t-key`, `t-on-click="() => this.openSites(card)"`, `t-out`.

L'`orm` respecte les droits et les règles multi-société : chacun ne compte que les chantiers qu'il peut voir.

## 27-4 · Couleurs et graphique

- Odoo livre Chart.js (`web/static/lib/Chart`) et l'outil `useChart` (`web/static/src/core/utils/chart_hook.js`) : il charge la librairie avant l'affichage (`loadBundle("web.chartjs_lib")`), dessine le graphique une fois le composant affiché et le redessine à chaque changement. Exemple dans Odoo : le widget `gauge`.
- Dans la classe : `chart = useChart(() => this.getChartConfig());` ; `getChartConfig()` renvoie la configuration Chart.js (`type: "doughnut"`, les libellés, les nombres et les couleurs des cartes).
- Dans le template : `<canvas t-ref="this.chart.ref"/>` dans un bloc de hauteur fixe, et `t-attf-style` pour colorer chaque carte.
- `type` : `"bar"`, `"pie"`, `"line"`… Le reste suit la documentation de Chart.js. Avant de dessiner à la main, voir si les vues graphique et tableau croisé d'Odoo suffisent.
