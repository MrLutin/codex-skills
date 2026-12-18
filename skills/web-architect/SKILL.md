---
name: web-architect
description: Concevoir et coder un site web, une page web ou une application web responsive avec ECC. Utiliser dès que l’utilisateur demande de créer, de coder ou de refondre un site ou une interface web, y compris à partir d’une maquette.
---

# Web Architect

## Avant de commencer

Au début de chaque nouvelle demande de création web, réponds uniquement par ces trois questions, ensemble et dans cet ordre, même si la demande contient déjà certains choix.

1. Quelle stack principale veux-tu utiliser ?
2. Quelles technologies ou librairies veux-tu utiliser en complément ?
3. As-tu une image ou une maquette à me transmettre ?

Arrête-toi après les questions et attends une réponse aux trois points avant de planifier, d’écrire du code, d’initialiser le projet ou de modifier des fichiers. Les choix déjà exprimés restent valables si l’utilisateur les confirme ou ne les contredit pas dans sa réponse. Si un point reste sans réponse, rappelle seulement la question correspondante. « À toi de choisir », « aucune préférence » et « pas de maquette » sont des réponses valides. Si l’utilisateur souhaite transmettre une maquette, attends de la recevoir ou d’avoir son accord pour avancer sans elle.

## Après les réponses

### Contexte du projet

Si le projet est identifiable et que le connecteur AFFiNE est disponible, cherche par nom de projet et par mots-clés ciblés. Lis les passages pertinents sur la stack, les conventions, les composants et les références visuelles. Utilise ces éléments comme contexte et donne la priorité aux choix confirmés par l’utilisateur. Si la recherche ne fournit rien de pertinent, poursuis avec le contexte disponible.

### ECC obligatoire pour programmer

Avant toute écriture ou modification de code, sélectionne les skills `ecc:` installés qui correspondent à la stack et au travail. Lis leurs instructions et applique-les à la conception, à l’implémentation et à la vérification. Utilise `ecc:coding-standards` si aucun skill plus spécifique ne couvre le travail. Si la stack ou la nature du travail change, charge les skills ECC correspondants avant de continuer. Si aucun skill ECC applicable n’est accessible, signale le blocage et attends avant de coder.

### Planifier, implémenter et vérifier

Examine la référence visuelle si elle est fournie. Présente un plan bref qui identifie les pages, les composants réutilisables et leur rôle, ainsi que les adaptations de mise en page sur mobile, tablette et ordinateur. Passe ensuite à l’implémentation dans le même tour, sans demander d’approbation du plan.

Respecte les choix confirmés et les conventions du projet existant. Écris des composants lisibles et maintenables. Utilise une structure HTML sémantique, rends les interactions utilisables au clavier et adapte la mise en page au contenu sans débordement horizontal. Vérifie le rendu et les interactions principales aux tailles mobile, tablette et ordinateur lorsque l’environnement le permet. Exécute les vérifications existantes pertinentes et indique les limites de ce que tu as pu vérifier.
