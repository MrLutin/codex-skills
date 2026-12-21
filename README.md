# Codex Skills

Collection de compétences au format standard Agent Skills, utilisables par Codex, Claude et d'autres agents compatibles.

## Catalogue

| Skill | Utilisation |
| --- | --- |
| [configure-nightwatch](skills/configure-nightwatch/SKILL.md) | Configurer Nightwatch, la collecte d'événements, l'échantillonnage et la rédaction des données sensibles. |
| [deploying-to-cloud](skills/deploying-to-cloud/SKILL.md) | Déployer et gérer des applications et ressources Laravel Cloud. |
| [fortify-development](skills/fortify-development/SKILL.md) | Développer l'authentification Laravel Fortify. |
| [infer-conventions](skills/infer-conventions/SKILL.md) | Examiner les conventions d'un projet Laravel et les consigner. |
| [laravel-best-practices](skills/laravel-best-practices/SKILL.md) | Appliquer les pratiques Laravel pour PHP, Eloquent, les routes et la sécurité. |
| [livewire-development](skills/livewire-development/SKILL.md) | Créer et maintenir des interfaces Livewire. |
| [tailwindcss-development](skills/tailwindcss-development/SKILL.md) | Concevoir des interfaces avec Tailwind CSS. |
| [testing-best-practices](skills/testing-best-practices/SKILL.md) | Concevoir et réviser des tests Laravel. |
| [web-architect](skills/web-architect/SKILL.md) | Concevoir et coder des interfaces web responsives avec ECC, après trois questions de configuration. |

Les fichiers SKILL.md suivent le format Agent Skills. Les outils peuvent utiliser des dossiers de découverte différents; l'installateur place chaque skill dans le dossier adapté.

## Installation

Le dépôt est public. Il faut Python 3 et Git; aucune connexion GitHub n'est requise.

### Installer pour Codex et Claude

~~~bash
git clone --depth 1 https://github.com/MrLutin/codex-skills.git
cd codex-skills
python3 install.py
~~~

Par défaut, l'installateur copie les skills dans les dossiers utilisateur de Codex et Claude. Pour n'installer que l'un des deux :

~~~bash
python3 install.py --agent codex
python3 install.py --agent claude
~~~

### Installer dans un projet

Cette option crée les dossiers .agents/skills et .claude/skills dans le projet :

~~~bash
python3 install.py --project /chemin/du/projet
~~~

Pour conserver le dépôt applicatif sans copies de skills, utilise plutôt l'installation utilisateur ci-dessus.

### Hermes et autres agents

Les skills sont des dossiers portables contenant SKILL.md et leurs références. Pour un agent utilisant un autre dossier de découverte, installe-les vers son chemin officiel :

~~~bash
python3 install.py --destination /chemin/vers/le-dossier-de-skills
~~~

Consulte la documentation de l'agent pour déterminer ce chemin. L'installateur ne suppose pas un emplacement Hermes ou autre qui pourrait changer selon la version.

### Mettre à jour

Dans le clone :

~~~bash
git pull --ff-only
python3 install.py --update
~~~

Ajoute --agent codex, --agent claude, --project /chemin/du/projet ou --destination /chemin/vers/le-dossier pour cibler l'installation existante.

Sans --update, l'installateur protège toute installation existante dont les fichiers diffèrent de la source.
