# B3 · L'IA au service du développeur Odoo

Objectif : installer un assistant de code, lui donner le contexte du projet, lui confier une vraie tâche sur ce dépôt et garder le contrôle. Tout a été filmé en direct sur deux machines de test (Windows 11 et Ubuntu Desktop 24.04), en décembre 2026, avec VS Code 1.151 et Claude Code 2.1.358.

L'outil montré est Claude Code (Anthropic), celui que l'on utilise chez esacode. Il en existe d'autres (GitHub Copilot, Cursor, ChatGPT) : les bonnes pratiques ci-dessous valent pour tous.

## B3-1 · Coder à l'heure de l'IA

Un assistant de code n'est pas un moteur de recherche : il lit le projet, propose du code, modifie les fichiers, lance les commandes et les tests. Le développeur valide chaque étape.

- **Ce que ça apporte** : sur ce dépôt, un champ, une contrainte, les vues, la traduction et un test ont été faits en quelques minutes, chaque modification relue (voir B3-3). En lisant le projet, l'assistant a aussi relevé deux vraies erreurs dans la documentation.
- **Les bases restent indispensables** : l'IA se trompe avec assurance, par exemple avec du code d'une ancienne version (`<tree>` au lieu de `<list>`, `attrs` au lieu de `invisible`). Sans savoir lire une vue ou une contrainte, impossible de relire son travail.
- **Quatre points de vigilance** : la sécurité (ni mot de passe, ni clé, ni données clients dans la conversation), les tests (eux seuls disent si le code marche), la formation (les outils changent vite) et le coût (un abonnement payant).

## B3-2 · Préparer son poste

Claude Code demande un abonnement payant (Pro, Max, Team, Enterprise) ou un compte Console. L'offre gratuite ne suffit pas.

### Windows

1. VS Code : télécharger l'installateur sur le site officiel. Pendant l'installation, garder la case **Ajouter à PATH** : elle permet de lancer `code .` depuis un terminal.
2. Claude Code, dans PowerShell (pas besoin d'être administrateur) :

   ```powershell
   irm https://claude.ai/install.ps1 | iex
   ```

3. Si l'installation signale que `C:\Users\<toi>\.local\bin` n'est pas dans le PATH : **Paramètres › Variables d'environnement › Path › Nouveau**, coller ce dossier, valider, puis ouvrir un **nouveau** terminal.

   ```powershell
   claude --version
   code --version
   ```

4. Git pour Windows est conseillé mais pas obligatoire : sans lui, Claude Code utilise PowerShell.

### Ubuntu

```bash
sudo apt install git curl
git clone https://github.com/esacodeorg/odoo-dev-chantiers.git
curl -fsSL https://claude.ai/install.sh | bash
```

VS Code s'installe depuis le Centre d'applications. Même piège que sous Windows : si `~/.local/bin` n'est pas dans le PATH :

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc && source ~/.bashrc
claude --version
```

### L'extension

Dans VS Code, **Extensions**, chercher Claude Code. Vérifier l'éditeur avant d'installer : **Anthropic**, badge vérifié, identifiant `anthropic.claude-code`. Au premier lancement, la connexion se fait avec ton compte, dans le navigateur.

## B3-3 · Contexte et tâche

1. Ouvrir le dépôt et lancer `claude`. Le projet déclare un serveur MCP : on peut continuer sans. Règle : n'active que ce que tu connais.
2. `/init` : Claude lit le projet et écrit `CLAUDE.md` (commandes, structure, conventions). Il demande une permission par commande : n'accepter que des lectures. Sur ce dépôt, il a relevé deux vraies erreurs (README, commentaire), vérifiées puis corrigées.
3. Dans l'extension, mode **Manual**, puis une tâche précise avec la version et le chemin de la source :

   > Sur construction.site, ajoute un champ end_date (Date, label Planned End Date), interdit une date de fin avant start_date, affiche-le dans le formulaire et la liste, et ajoute la traduction dans fr.po. La source d'Odoo 20 est dans /usr/lib/python3/dist-packages/odoo.

4. Il lit la source d'Odoo 20 avant d'écrire. Il propose un script python qui modifierait tout d'un coup : refusé, car aucun diff ne serait relu. Il modifie alors fichier par fichier : champ, `models.Constraint`, vues `list` et formulaire, version du manifeste, `fr.po`, un test.
5. Les tests échouent d'abord : `FATAL: role "esacode" does not exist`. C'est l'environnement, pas le code. Le rôle PostgreSQL est créé (le mot de passe sudo est tapé par toi, jamais donné à l'IA), puis : `0 failed, 0 error(s) of 9 tests`.

## B3-4 · Un module complet : le registre des incidents de cybersécurité

Le besoin : un e-mail « Facture en retard, cliquez ici » arrive sur un chantier. Sans registre, personne ne sait où le signaler ni qui s'en occupe. Le prompt sert de cahier des charges (mode **Manual**, en anglais) :

   > Create a new Odoo 20 Community module in addons/security_incident: a register of cybersecurity incidents for the company. Model security.incident (inherits mail.thread): name, incident_type (phishing, leaked password, lost device, ransomware, other), severity (low, medium, high, critical), reporter_id (res.users, default current user), date (default now), description, actions_taken, state (new, in_progress, resolved; tracked). Buttons Start and Resolve; resolving without actions_taken raises a UserError. Views: kanban grouped by state, list, form with statusbar and chatter, search with filters by severity and state. Menu Security Incidents. Security: a group Security Manager; only its members can read and write incidents (Odoo 20 ir.access). Demo data: 3 incidents. Strings in English, and i18n/fr.po with every French translation. Tests in tests/. The Odoo 20 source is in /usr/lib/python3/dist-packages/odoo. Run the tests with the command from CLAUDE.md and fix until they pass.

Déroulé (environ une demi-heure, chaque fichier relu et accepté) :

1. Il lit le projet, la source d'Odoo 20 et le module `maintenance` comme exemple. Il propose un script qui écrit tout : refusé, un fichier à la fois.
2. Il écrit le manifeste, le modèle `security.incident` (statut suivi), un privilège et le groupe *Security Manager* (administrateur inclus), les droits au format `ir.access` d'Odoo 20, les vues, le menu, 3 incidents de démonstration et les tests.
3. Premier essai : 5 tests sur 6. Dans Odoo 20, un changement suivi devient un message de type `tracking` : il le vérifie dans la source du module `mail`, corrige le test, puis 6 sur 6.
4. Il exporte les textes du module et écrit `i18n/fr.po` ; les tests repassent avec le français chargé.
5. Son résumé signale ce qui peut surprendre : les données de démonstration restent en anglais, et les cartes du kanban ne se déplacent pas, pour que la règle « pas de résolution sans actions menées » ne soit pas contournée.

Vérification dans Odoo, sur une base de démonstration en français :

```bash
odoo db init secu --with-demo --language fr_FR
odoo -d secu -i security_incident --addons-path=addons --http-port=8899
```

Menu *Incidents de sécurité* : kanban par statut, liste, filtres par gravité et statut. Un incident « hameçonnage, gravité élevée » est déclaré, démarré, puis *Résoudre* sans actions menées est refusé ; une fois les actions décrites, il est résolu, chaque étape tracée dans l'historique.

Les bases restent indispensables : ce sont elles qui permettent de juger le travail (un droit d'accès manquant cache un menu, une règle métier se prouve par un test, une traduction couvre chaque texte).

## B3-5 · Les bonnes pratiques

- **Une tâche, un commit.** Relire les fichiers dans Source Control, un message clair, puis pousser seulement après vérification.
- **Les secrets.** `.env` est dans `.gitignore`. Pour que l'assistant ne le lise pas, `.claude/settings.json` :

  ```json
  {
    "permissions": {
      "deny": ["Read(./.env)", "Read(./.env.*)"]
    }
  }
  ```

  Attention : `.env.*` bloque aussi `.env.example`. Ne jamais coller de clé, de mot de passe ni de données clients dans le chat.
- **Un CLAUDE.md complet.** Y écrire la commande de test exacte, pour qu'elle serve à chaque session.
- **Ta version, toujours.** Dans un dossier vide, sans contexte, la même demande donne une réponse « Syntaxe Odoo 18+ » : l'IA devine. Donner « Odoo 20 » et le chemin de la source.
- **Le mode Manual pour commencer.** Les modes de l'extension : Manual (demande avant chaque modification), Accept edits, Plan, Auto.
- **Vérifier l'éditeur** de toute extension avant de l'installer.

Si l'IA se trompe : les tests le montrent, et un commit par tâche permet de revenir en arrière en une commande.

## Conclusion de la série

La vidéo 36 rappelle l'objectif de départ, développer un vrai module Odoo 20 Community de A à Z, et le chemin parcouru. Pour une question ou un thème à proposer : [www.esacode.org](https://www.esacode.org) ou les commentaires des vidéos.
