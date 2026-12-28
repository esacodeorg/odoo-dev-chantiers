# B1 · Installer Odoo 20 Community sans Docker

Objectif : installer Odoo 20 Community directement sur un système, de trois façons. Toutes les commandes ci-dessous ont été testées dans des machines virtuelles (décembre 2026, Odoo 20.0.20261227).

Documentation officielle : [Packaged installers](https://www.odoo.com/documentation/20.0/administration/on_premise/packages.html) et [Source install](https://www.odoo.com/documentation/20.0/administration/on_premise/source.html).

## B1-1 · Ubuntu Desktop 24.04 : le paquet .deb

- Le paquet `.deb` d'Odoo 20 supporte Ubuntu Noble (24.04 LTS).
- PostgreSQL d'abord (Ubuntu 24.04 installe PostgreSQL 16, le minimum pour Odoo 20) :

```
sudo apt install postgresql -y
psql --version
```

- Le paquet : <https://nightly.odoo.com/20.0/nightly/deb/>, fichier `odoo_20.0.latest_all.deb` (un nouveau paquet chaque nuit).
- Installation graphique : clic droit sur le fichier, *Ouvrir avec Centre d'applications*, *Installer*. L'avertissement « paquet tiers » est normal : le paquet ne vient pas du magasin Ubuntu.
- Ou en terminal :

```
sudo apt install ./odoo_20.0.latest_all.deb
```

- Le paquet crée le service `odoo` (actif et lancé au démarrage), l'utilisateur PostgreSQL `odoo` et `/etc/odoo/odoo.conf` :

```
systemctl status odoo
sudo cat /etc/odoo/odoo.conf
```

- Odoo répond sur <http://localhost:8069> : formulaire de création de la première base. Note le mot de passe maître généré.
- Autre méthode, le dépôt d'Odoo (mises à jour avec `sudo apt-get upgrade`) :

```
wget -q -O - https://nightly.odoo.com/odoo.key | sudo gpg --dearmor -o /usr/share/keyrings/odoo-archive-keyring.gpg
echo 'deb [signed-by=/usr/share/keyrings/odoo-archive-keyring.gpg] https://nightly.odoo.com/20.0/nightly/deb/ ./' | sudo tee /etc/apt/sources.list.d/odoo.list
sudo apt-get update && sudo apt-get install odoo
```

- Rapports PDF : `wkhtmltopdf` (version 0.12.6) n'est pas installé avec le paquet ; il faut l'ajouter à la main.

## B1-2 · Ubuntu Server 26.04 : depuis les sources

- Odoo 20 demande Python 3.12 au minimum (Ubuntu 26.04 : Python 3.14) et PostgreSQL 16 au minimum (Ubuntu 26.04 : PostgreSQL 18).

```
sudo apt install postgresql postgresql-client
sudo -u postgres createuser -d -R -S $USER
createdb $USER
git clone --branch 20.0 --depth 1 https://github.com/odoo/odoo.git
cd odoo
sudo apt install python3-venv python3-dev build-essential libldap2-dev libpq-dev libsasl2-dev
python3 -m venv ~/b1/venv
source ~/b1/venv/bin/activate
pip install -r requirements.txt
python3 odoo-bin --addons-path=addons -d mydb
```

- Par défaut, Odoo 20 n'écoute que sur `127.0.0.1` (`--http-interface`, dans `odoo/tools/config.py`). Pour y accéder depuis une autre machine :

```
python3 odoo-bin --addons-path=addons -d mydb --http-interface=0.0.0.0
```

- Nouvelle base : identifiant `admin`, mot de passe `admin`, à changer tout de suite.

## B1-3 · Windows 11 : l'installateur officiel

- La documentation réserve Windows aux tests ou à un seul utilisateur, pas à la production.
- L'installateur : <https://nightly.odoo.com/20.0/nightly/windows/>, fichier `odoo_setup_20.0.latest.exe`.
- Si Windows affiche « Windows a protégé votre ordinateur » : *Informations complémentaires*, *Exécuter quand même*, puis accepter la demande d'autorisation.
- Composants : serveur Odoo et serveur PostgreSQL (téléchargé pendant l'installation, PostgreSQL 16).
- Valeurs par défaut : PostgreSQL `localhost`, port `5432`, utilisateur `openpg` / `openpgpwd` ; utilisateur Odoo `odoo` / `odoopwd`. À changer sur un vrai poste.
- Dossier : `C:\Program Files\Odoo 20.0.<date>` (`nssm`, `PostgreSQL`, `python`, `server`, `Uninstall.exe`).
- Deux services Windows en démarrage automatique : `odoo-server-20.0` et `PostgreSQL_For_Odoo` (arrêter ou démarrer depuis *Services*).
- Configuration : `server\odoo.conf`.
- À la fin, *Démarrer Odoo* ouvre <http://localhost:8069>.
