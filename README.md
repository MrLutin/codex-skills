# Codex Skills

Collection privée de skills personnels pour Codex.

| Skill | Usage |
| --- | --- |
| [web-architect](skills/web-architect/SKILL.md) | Concevoir et coder des interfaces web responsives avec ECC, après trois questions de configuration. |

## Installation rapide

Il faut Python 3, Git, et un accès authentifié au dépôt privé.

### macOS et Linux

```bash
git clone https://github.com/MrLutin/codex-skills.git
cd codex-skills
python3 install.py
```

### Windows (PowerShell)

```powershell
git clone https://github.com/MrLutin/codex-skills.git
cd codex-skills
py -3 install.py
```

Si tu préfères, dans une conversation Codex, demande :

```text
$skill-installer Installe MrLutin/codex-skills depuis skills/web-architect.
```

Le dépôt nécessite une session GitHub authentifiée. Le script installe les skills dans le dossier utilisateur `~/.agents/skills`, en conservant le chemin du skill déjà installé dans `$CODEX_HOME/skills` le cas échéant.

### ECC (dépendance obligatoire de web-architect)

Sur les versions de Codex CLI qui prennent en charge les plugins natifs, exécute ces commandes si ECC n'est pas déjà installé :

```bash
codex plugin marketplace add affaan-m/ECC
codex plugin add ecc@ecc
codex plugin list --json
```

Pour Codex Desktop, tu peux également installer ECC depuis le catalogue des plugins. Une fois ECC et web-architect disponibles, lance une nouvelle conversation et invoque le skill avec `$web-architect`.

## Environnement cloud et projet

Sur une VM, un Codespace ou un environnement Codex offrant un terminal avec accès GitHub, utilise les mêmes instructions. Installe les skills et ECC pendant la configuration de l'environnement, avant de lancer l'agent.

Pour rendre les skills disponibles au niveau d'un projet précis, depuis la racine de ce projet :

```bash
git clone https://github.com/MrLutin/codex-skills.git /tmp/codex-skills
python3 /tmp/codex-skills/install.py --project .
```

Sur un environnement éphémère, ajoute ces opérations au script de configuration. Le clonage nécessite un accès en lecture au dépôt privé, par exemple une clé SSH déployée en lecture seule ou un secret GitHub géré par le fournisseur cloud. Ne mets pas de jeton dans le dépôt ni dans l'URL de clonage. Si le service cloud n'autorise pas l'installation d'ECC, le skill ne peut pas réaliser la phase de programmation.

Les skills locaux du projet résident dans `.agents/skills`. AFFiNE est consulté si son connecteur est disponible dans l'environnement concerné.

## Mise à jour

Dans le clone du dépôt :

```bash
git pull --ff-only
python3 install.py --update
```

Ajoute `--project /chemin/du/projet` si l'installation précédente était locale au projet. Sous Windows, remplace `python3` par `py -3`. Sans `--update`, le script protège une installation existante qui diffère du dépôt.

## Références

- [Documentation officielle des skills Codex](https://developers.openai.com/codex/skills)
- [ECC — installation Codex](https://github.com/affaan-m/ECC#codex-app-and-cli)
