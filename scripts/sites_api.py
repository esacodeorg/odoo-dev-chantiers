# Vidéo 26 : un script Python, en dehors d'Odoo, qui utilise l'API JSON-2.
# Avant de le lancer :
#   pip install requests
#   créer une clé API (Mes préférences > Sécurité > Create API Key)
#   PowerShell : $env:ODOO_API_KEY = "<la clé>"
#   bash : export ODOO_API_KEY="<la clé>"
#   adapter X-Odoo-Database au nom de ta base
import os

import requests

URL = "http://localhost:8069/json/2"
HEADERS = {
    "Authorization": f"bearer {os.environ['ODOO_API_KEY']}",
    "X-Odoo-Database": "chantiers05",
}


def call(model, method, **params):
    params["context"] = {"lang": "fr_FR"}
    response = requests.post(
        f"{URL}/{model}/{method}", json=params, headers=HEADERS)
    if not response.ok:
        error = response.json()
        raise SystemExit(f"{response.status_code} {error['message']}")
    return response.json()


# Lire : les chantiers en cours
sites = call("construction.site", "search_read",
             domain=[("state", "=", "in_progress")],
             fields=["name", "progress"])
for site in sites:
    print(site["name"], "-", round(site["progress"]), "%")

# Les autres exemples de la vidéo (à décommenter un par un) :
# partner = call("res.partner", "search_read",
#                domain=[("name", "=", "Groupe Baobab")],
#                fields=["id"], limit=1)
# new_ids = call("construction.site", "create", vals_list=[{
#     "name": "Résidence Bassam",
#     "partner_id": partner[0]["id"],
#     "start_date": "2027-01-11",
# }])
# call("construction.site", "write", ids=new_ids,
#      vals={"budget": 85000000})
# call("construction.site", "action_start", ids=new_ids)
