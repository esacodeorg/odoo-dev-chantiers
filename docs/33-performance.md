# 33 · La performance

Objectif : mesurer avant d'optimiser, puis éviter les erreurs de performance les plus fréquentes.

## 33-1 · Mesurer avant d'optimiser

- Dans Odoo, ce qui coûte le plus cher, ce sont souvent les requêtes SQL envoyées à la base.
- Le profileur, en mode développeur : menu de l'insecte › « Activer le profilage ». Une fenêtre demande une durée (5 minutes, 1 heure…) : passé ce délai, il se coupe tout seul. À utiliser avec prudence en production, car il ajoute de la charge au serveur.
- Recliquer sur « Activer le profilage » pour enregistrer (« Enregistrer le sql » coché), faire l'action à mesurer, puis couper l'interrupteur.
- Résultats : Paramètres › Technique › Profils. Une ligne par appel du navigateur, regroupées par session ; colonne « Nombre de requêtes » (masquée par défaut). La liste des chantiers (`web_search_read`) : 6 requêtes (2 vérifications internes, les chantiers avec `LIMIT 80`, 2 pour les étiquettes, 1 pour les clients).
- Dans la fiche d'un profil, le bouton « SQL queries » liste chaque requête, sa durée, et « Explain Analyze ».
- Odoo supprime les profils de plus de 30 jours.
- Pour surveiller dans la durée : `assertQueryCount` (`odoo/tests/common.py`), utilisé par Odoo dans ses tests de performance (`crm/tests/test_performances.py`).

## 33-2 · Le piège de la boucle

- `test_task_count_queries` : dix chantiers, une tâche chacun, cache vidé (`invalidate_all`), puis `with self.assertQueryCount(1):` autour de la lecture de `task_count`.
- Un `search_count` dans une boucle : `Query count more than expected … 10 > 1`. Une requête par chantier : le piège « N + 1 ».
- La façon d'Odoo (`project/models/project_project.py`) : `_read_group(domaine, ['site_id'], ['__count'])`, une seule requête pour tous les chantiers, sans ramener les tâches.
- Boucler sur des enregistrements est normal ; ce qui coûte, c'est une recherche, un comptage ou une création dans la boucle.

## 33-3 · Index et créations en lot

- `site_id` des tâches est cherché partout : `index=True`, comme `order_id` de `sale.order.line`. Python modifié : redémarrer, puis mettre à niveau.
- Vérifier : Paramètres › Technique › Champs, fiche du champ, « Index : B-tree » ; ou dans la base :

```
docker compose exec db psql -U odoo -d <base> -c "\di construction_site_task*"
```

- Créer en lot : `create(liste_de_valeurs)`. `test_create_in_batch` : 100 tâches dans une boucle = 101 requêtes ; en lot = 2 (les valeurs par défaut et un seul `INSERT`).
- Un index a un coût (disque, écritures) : seulement sur les champs souvent cherchés ou filtrés.
- Les habitudes : mesurer d'abord ; pas de `search`, `search_count` ni `create` dans une boucle ; compter avec `_read_group` ; créer en lot ; un test `assertQueryCount` sur ce qui doit rester rapide.
