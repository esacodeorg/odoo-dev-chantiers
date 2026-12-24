# 24 · Modèles d'e-mail et fichiers de données

Objectif : envoyer la fiche chantier au client par e-mail, avec le PDF en pièce jointe, puis prévenir le client automatiquement quand le chantier est terminé.

Références dans Odoo : `event/data/mail_template_data.xml` (badge envoyé après une inscription), `sale/models/sale_order.py` (`action_quotation_send`, `_send_order_notification_mail`).

## 24-1 · Le modèle d'e-mail

`data/mail_template_data.xml` :

```xml
<data noupdate="1">
    <record id="mail_template_site_sheet" model="mail.template">
        <field name="name">Site: Send Site Sheet</field>
        <field name="model_id" ref="model_construction_site"/>
        <field name="subject">Site Sheet - {{ object.name }}</field>
        <field name="description">Sends the site sheet</field>
        <field name="use_default_to" eval="True"/>
        <field name="body_html" type="html">
<div>
    <p>
        Hello <t t-out="object.partner_id.name or ''"/>,
        ...
    </p>
</div></field>
        <field name="report_template_ids"
               eval="[(4, ref('action_report_construction_site'))]"/>
    </record>
</data>
```

- `{{ … }}` dans le sujet (texte simple), `t-out` dans le corps (HTML, QWeb). `object` = le chantier.
- `use_default_to` : le destinataire est le client du document (`partner_id`).
- `description` : sans elle, le modèle n'apparaît pas dans la liste par défaut (filtre « Modèles de base »).
- `report_template_ids` : joint le rapport de la vidéo 23 en PDF.
- Dans le manifeste, le fichier vient après le rapport qu'il utilise.

Pour voir le modèle : Paramètres › Technique › Modèles d'e-mail (mode développeur), bouton Aperçu.

## 24-2 · Le bouton Envoyer par e-mail

`models/construction_site.py` : `action_send_email` renvoie la fenêtre d'envoi d'Odoo, `mail.compose.message`, avec `default_template_id`, `default_model`, `default_res_ids` et `default_composition_mode='comment'`. La vue ajoute un bouton `type="object"`.

Le message et le PDF restent dans le chatter du chantier.

**Croix rouge « Échec de la connexion » ?** L'Odoo de développement n'a pas de serveur d'e-mail. En production : Paramètres › E-mails › Utiliser les serveurs de messagerie personnalisés (serveur SMTP de l'hébergeur ou de la messagerie).

## 24-3 · L'e-mail automatique et noupdate

Deuxième modèle `mail_template_site_done`, envoyé dans `action_done` :

```python
template = self.env.ref(
    'construction_site.mail_template_site_done')
for site in self:
    site.message_post_with_source(
        template, subtype_xmlid='mail.mt_comment')
```

`noupdate="1"` : Odoo crée ces enregistrements une seule fois (à l'installation, ou quand ils sont nouveaux), puis ne les écrase plus à la mise à niveau. Ce que l'utilisateur modifie dans le modèle est conservé ; le bouton « Réinitialiser le modèle » remet la version du fichier.

Conséquence pour le développeur : une modification du fichier n'est pas appliquée aux bases où le modèle existe déjà.

Python modifié : redémarrer, puis mettre à niveau.

## Traductions

Nom, sujet et description : une entrée chacun. Le corps (`body_html`) se traduit en un seul bloc : on recopie le HTML et on traduit le texte.

Bouton : Send by Email → Envoyer par e-mail.
