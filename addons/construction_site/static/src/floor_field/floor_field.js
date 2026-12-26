// Vidéo 28 : widget de champ « floors », un petit immeuble pour le nombre de niveaux
import { Component, t, useProps } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { registry } from "@web/core/registry";
import {
    standardFieldProps,
} from "@web/views/fields/standard_field_props";

export class FloorField extends Component {
    static template = "construction_site.FloorField";
    // standardFieldProps : record, name, readonly ; maxFloors : option de la vue
    props = useProps({
        ...standardFieldProps,
        maxFloors: t.number().optional(10),
    });

    get value() {
        return this.props.record.data[this.props.name] || 0;
    }

    // les niveaux à dessiner, du haut vers le bas, au plus maxFloors
    get floors() {
        const count = Math.min(this.value, this.props.maxFloors);
        return Array.from({ length: count }, (_, index) => count - index);
    }

    // vidéo 28-3 : ajouter ou retirer un niveau (jamais sous zéro)
    async change(step) {
        const value = Math.max(0, this.value + step);
        await this.props.record.update({ [this.props.name]: value });
    }
}

export const floorField = {
    component: FloorField,
    displayName: _t("Floors"),
    supportedTypes: ["integer"],
    // options="{'max_floors': 5}" dans la vue → prop maxFloors
    extractProps: ({ options }) => ({
        maxFloors: options.max_floors,
    }),
};

// nom à écrire dans la vue : widget="floors"
registry.category("fields").add("floors", floorField);
