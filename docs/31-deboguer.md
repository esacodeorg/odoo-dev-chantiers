# 31 · Déboguer

Objectif : comprendre ce qui se passe dans Odoo, et trouver une erreur vite. Les logs, la lecture d'un traceback, le mode développeur, `odoo shell` et le débogueur Python.

## 31-1 · Lire les logs

- Le journal en direct : `docker compose logs -f odoo`.
- Une ligne : date et heure, numéro du processus, niveau, base de données, logger (qui parle), message.
- Comme Odoo (`crm/models/crm_lead.py`) : `import logging`, puis `_logger = logging.getLogger(__name__)` en haut du fichier.
- Dans `action_start` : `_logger.info("Site %s started by %s", site.name, self.env.user.name)`.
- Niveaux : `debug`, `info`, `warning`, `error`. Par défaut, Odoo affiche à partir de `info` (option `--log-level`).
- Les valeurs passent en arguments avec `%s`, pas dans une f-string : le message n'est construit que s'il est affiché. Les logs restent en anglais, ils ne se traduisent pas.
- Pas de `print()` : ni date, ni niveau, ni module.

## 31-2 · Lire une erreur, le mode développeur

- Une faute de frappe (`partner_idd`) : Odoo affiche « Oups ! ». « Voir les détails techniques » montre le traceback.
- Un traceback se lit de bas en haut : la dernière ligne donne l'erreur (`AttributeError`), juste au-dessus notre fichier, la ligne et le code fautif. Plus haut, c'est le code d'Odoo.
- La même trace est dans le journal, sous la ligne `ERROR`.
- Seul le code d'une méthode change : un redémarrage suffit.
- Mode développeur : Paramètres › Outils développeur › Activer le mode développeur, ou `?debug=1` dans l'adresse.
- En survolant un libellé : nom technique du champ, modèle, type, relation.
- Le menu de l'insecte : métadonnées (identifiant, créateur, dates), modèle, vue, champs. Le menu Paramètres › Technique : modèles, vues, actions, rubriques (menus).
- Il ne donne aucun droit en plus ; à désactiver après usage.

## 31-3 · Le débogueur Python

- `docker compose run --rm odoo odoo shell -d chantiers` : une console Python sur la base, avec `env`. Rien n'est enregistré sans `env.cr.commit()`.
- `breakpoint()` arrête le code. pdb a besoin d'un terminal attaché : `docker compose stop odoo`, puis `docker compose run --rm --service-ports odoo`.
- Commandes : `p` (afficher), `n` (ligne suivante), `s` (entrer dans la fonction), `c` (continuer), `q` (quitter).
- Ensuite : enlever `breakpoint()`, Ctrl+C, `docker compose up -d`. Oublié dans le code, il provoque l'erreur `bdb.BdbQuit` avec un serveur normal.
