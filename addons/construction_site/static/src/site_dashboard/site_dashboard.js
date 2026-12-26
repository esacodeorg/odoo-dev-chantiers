// Vidéo 27 : tableau de bord des chantiers, un composant OWL (action client)
import { Component, onWillStart, proxy, useProps } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { registry } from "@web/core/registry";
import { useChart } from "@web/core/utils/chart_hook";
import { useService } from "@web/core/utils/hooks";
import {
    standardActionServiceProps,
} from "@web/webclient/actions/action_plugin";

export class SiteDashboard extends Component {
    static template = "construction_site.SiteDashboard";
    props = useProps(standardActionServiceProps);
    // vidéo 27-4 : le graphique, avec Chart.js livré dans Odoo
    chart = useChart(() => this.getChartConfig());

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
            { state: "todo", label: _t("To Start"), color: "#64748b" },
            { state: "in_progress", label: _t("In Progress"),
              color: "#f59e0b" },
            { state: "done", label: _t("Done"), color: "#16a34a" },
            { state: "cancel", label: _t("Cancelled"), color: "#dc2626" },
        ].map((card) => ({ ...card, count: count[card.state] || 0 }));
    }

    // configuration Chart.js : un anneau, une part par état
    getChartConfig() {
        const cards = this.state.cards;
        return {
            type: "doughnut",
            data: {
                labels: cards.map((card) => card.label),
                datasets: [{
                    data: cards.map((card) => card.count),
                    backgroundColor: cards.map((card) => card.color),
                }],
            },
            options: { maintainAspectRatio: false },
        };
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
