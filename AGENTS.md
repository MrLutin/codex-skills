# Consignes pour les agents

Ce dépôt publie des skills portables au format Agent Skills pour Codex, Claude et les agents compatibles. Le catalogue et les instructions d'installation destinés aux utilisateurs se trouvent dans [README.md](README.md).

## Règles générales

- Lis le README et le `SKILL.md` des skills concernés avant de les modifier.
- Garde les skills indépendants de ce dépôt et utilisables depuis leur propre dossier.
- Préfère des instructions portables. Ne suppose pas la présence d'un outil, d'un serveur MCP, d'un chemin local ou d'un abonnement précis.
- N'ajoute pas de secrets, de données personnelles, de clés, de jetons ou de contenu propriétaire sans autorisation.
- N'ajoute pas de dépendance à l'installateur pour une amélioration qui peut rester dans la documentation d'un skill.
- N'annonce pas qu'un skill a été testé si les vérifications correspondantes n'ont pas été exécutées.

## Structure d'un skill

Chaque skill doit être dans `skills/<nom-en-kebab-case>/` et contenir un `SKILL.md` avec un frontmatter YAML valide. Le champ `name` doit correspondre au nom du dossier; `description` doit expliquer clairement la tâche couverte et les situations où l'agent doit activer le skill.

Tu peux ajouter des ressources utiles dans le même dossier, par exemple `references/`, `scripts/` ou `assets/`. Depuis le `SKILL.md`, référence-les avec des chemins relatifs et explique à l'agent quand les consulter. Garde le fichier principal concentré sur le déclenchement et le déroulement de la tâche.

## Proposer ou mettre à jour un skill

1. Crée une branche à partir de `main`, par exemple `feat/<nom-du-skill>` ou `docs/<sujet>`.
2. Pour un nouveau skill, ajoute `skills/<nom-du-skill>/SKILL.md` et uniquement les ressources nécessaires.
3. Mets à jour la table du catalogue dans `README.md` lorsqu'un skill est ajouté, renommé ou retiré.
4. Vérifie que le nom du dossier correspond au frontmatter, que les liens relatifs sont valides et que les instructions sont compréhensibles hors de leur projet d'origine.
5. Vérifie le comportement de l'installateur vers un dossier temporaire isolé avant de modifier `install.py`. Ne remplace pas une installation réelle pendant cette vérification.
6. Ouvre une pull request vers `main`. Garde une PR centrée sur un skill ou un changement cohérent; décris le besoin, les cas où l'agent doit l'activer, les fichiers ajoutés ou modifiés et les vérifications effectuées.

## Modifier l'installateur

L'installateur doit découvrir les dossiers contenant un `SKILL.md` et préserver les fichiers de chaque skill lors de l'installation. Toute modification à `install.py` doit documenter les options ou le comportement touchés dans le README, et inclure des vérifications pour Codex, Claude et les destinations personnalisées concernées.