# 32 · Les tests automatiques

Objectif : un petit programme qui vérifie notre code à notre place, à chaque modification.

## 32-1 · Premier test

- Odoo a des milliers de tests : un dossier `tests/` par module, un fichier par sujet, tous commencent par `test_` (voir `crm/tests`).
- Exemple court : `calendar/tests/test_res_users_calendars.py`.
- Chez nous : `construction_site/tests/__init__.py` importe `test_construction_site`. Rien à ajouter dans le `__init__.py` du module : Odoo trouve le dossier `tests/` tout seul.
- La classe hérite de `TransactionCase`. `@tagged('post_install', '-at_install')` : le test tourne une fois tous les modules installés.
- `setUpClass` prépare les données une seule fois (un client, un chantier). Chaque méthode `test_…` est un test ; on vérifie avec `assertEqual`, `assertTrue`, `assertRaises`.
- Lancer sur une base à part, jamais sur la vraie :

```
docker compose run --rm odoo odoo -d chantiers_test -i construction_site --test-tags /construction_site
```

- Sous Git Bash (Windows), `/construction_site` est pris pour un chemin : préfixer la commande par `MSYS_NO_PATHCONV=1`. PowerShell n'est pas concerné.
- À lire en bas : `0 failed, 0 error(s) of 3 tests`. Avec `-i`, Odoo ajoute deux suites JavaScript du module `web`.
- Chaque test tourne dans une transaction annulée à la fin : la base ne garde rien.

## 32-2 · Quand un test échoue

- Une erreur attendue : `with self.assertRaises(UserError):` autour de `action_start()` sans client.
- Un calcul : deux tâches, une faite, `assertEqual(self.site.progress, 50)`.
- La base existe déjà : `-u construction_site` au lieu de `-i`.
- Un calcul cassé (`done / total` sans `100 *`) : `FAIL: TestConstructionSite.test_progress`, le fichier, la ligne et `AssertionError: 0.5 != 50`, puis `1 failed … of 3 tests`.
- `FAIL` : une vérification est fausse. `ERROR` : le test lui-même plante. Le traceback se lit de bas en haut.
- On corrige un test qui se trompe, jamais pour faire passer un code faux.

## 32-3 · Les bonnes habitudes

- Une contrainte : `test_done_requires_tasks` attend une `ValidationError` sur `action_done()`.
- Un seul test : `--test-tags /construction_site:TestConstructionSite.test_done_requires_tasks`.
- Un test vérifie une seule chose, avec un nom qui la dit. Chaque règle métier importante a son test.
- Un bug corrigé : d'abord le test qui le montre. Les tests avant chaque commit, sur une base à part.
- Sans taper de commande : le menu de l'insecte (mode développeur) › « Exécuter les tests unitaires » ouvre HOOT, les tests JavaScript de l'interface d'Odoo, pas nos tests Python. Pour nos tests, VS Code lance la commande à notre place : `.vscode/tasks.json` (tâche « Tests construction_site »), puis menu Terminal › Exécuter la tâche. La base `chantiers_test` doit déjà exister (créée par la commande avec `-i` de la partie 1).
- Plus tard : `Form` (simuler un formulaire), `HttpCase` (une page dans un vrai navigateur), l'intégration continue sur GitHub (vidéo 35).
