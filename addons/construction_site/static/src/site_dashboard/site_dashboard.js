// Vidéo 27 : tableau de bord des chantiers, un composant OWL (action client)
import { Component, onWillStart, proxy, useProps } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import {
    standardActionServiceProps,
} from "@web/webclient/actions/action_plugin";

export class SiteDashboard extends Component {
    static template = "construction_site.SiteDashboard";
    props = useProps(standardActionServiceProps);

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");
        this.state = proxy({ cards: [] });
        // avant le premier affichage : on charge les nombres
        onWillStart(() => this.loadCards());
    }

    async loadCards() {
        const groups = await this.orm.formattedReadGroup(
            "construction.site", [], ["state"], ["__count"]);
        const count = {};
        for (const group of groups) {
            count[group.state] = group.__count;
        }
        this.state.cards = [
            { state: "todo", label: _t("To Start") },
            { state: "in_progress", label: _t("In Progress") },
            { state: "done", label: _t("Done") },
            { state: "cancel", label: _t("Cancelled") },
        ].map((card) => ({ ...card, count: count[card.state] || 0 }));
    }

    // au clic sur une carte : la liste des chantiers de cet état
    openSites(card) {
        this.action.doAction({
            type: "ir.actions.act_window",
            name: card.label,
            res_model: "construction.site",
            views: [[false, "list"], [false, "form"]],
            domain: [["state", "=", card.state]],
        });
    }
}

// le tag de l'action client (views/construction_site_dashboard.xml)
registry.category("actions").add(
    "construction_site.dashboard", SiteDashboard);
