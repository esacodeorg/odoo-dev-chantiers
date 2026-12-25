# Vidéos 26-4 et 26-5 : un serveur MCP qui donne à une IA (Claude, par exemple) trois outils
# sur nos chantiers : lister, créer, démarrer. Il appelle l'API JSON-2 avec une clé API.
# Avant de le lancer :
#   pip install mcp requests          (mcp version 2 : MCPServer, l'ancien FastMCP)
#   créer une clé API (Mes préférences > Sécurité > Create API Key)
#   PowerShell : $env:ODOO_API_KEY = "<la clé>"
#   bash : export ODOO_API_KEY="<la clé>"
#   adapter X-Odoo-Database au nom de ta base
# Tester sans IA : npx @modelcontextprotocol/inspector -e ODOO_API_KEY=$env:ODOO_API_KEY python scripts/mcp_chantiers.py
# Brancher à Claude Code : le fichier .mcp.json à la racine du projet.
import os

import requests
from mcp.server.mcpserver import MCPServer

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
        raise ValueError(response.json()["message"])
    return response.json()


mcp = MCPServer("Chantiers")


@mcp.tool()
def list_sites(state: str = "in_progress") -> list[dict]:
    """List construction sites by state: todo, in_progress or done."""
    return call("construction.site", "search_read",
                domain=[("state", "=", state)],
                fields=["name", "partner_id", "progress"])


@mcp.tool()
def create_site(name: str, customer: str, start_date: str) -> int:
    """Create a construction site. start_date format: YYYY-MM-DD."""
    partners = call("res.partner", "search_read",
                    domain=[("name", "ilike", customer)],
                    fields=["name"], limit=1)
    if not partners:
        raise ValueError(f"Customer not found: {customer}")
    ids = call("construction.site", "create", vals_list=[{
        "name": name,
        "partner_id": partners[0]["id"],
        "start_date": start_date,
    }])
    return ids[0]


@mcp.tool()
def start_site(site_id: int) -> str:
    """Start a construction site (To Start -> In Progress)."""
    call("construction.site", "action_start", ids=[site_id])
    return "Site started"


if __name__ == "__main__":
    mcp.run()
