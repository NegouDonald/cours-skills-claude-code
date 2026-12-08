---
name: explique-code
description: Explique en français simple le fonctionnement d'un module, d'un dossier ou d'un fichier du projet, pour un développeur qui le découvre. À utiliser quand on demande comment fonctionne une partie du code, sans demander de la modifier.
argument-hint: [chemin ou nom du module]
---

Explique la partie du code demandée à un développeur qui découvre le projet.

Cible : $ARGUMENTS

1. Si la cible est un nom de module plutôt qu'un chemin, trouve d'abord le dossier correspondant. Lance ensuite `${CLAUDE_SKILL_DIR}/scripts/lister-fichiers.sh <chemin>` pour obtenir la liste des fichiers et leur taille.
2. Liste les fichiers importants et le rôle de chacun en une phrase.
3. Décris le parcours principal : par où une requête ou une donnée entre, quelles couches elle traverse, où elle est enregistrée ou affichée.
4. Termine par un résumé de trois lignes maximum.

Pour la forme et la longueur, suis le modèle de `${CLAUDE_SKILL_DIR}/exemple.md`.
Explique seulement : ne signale pas de problèmes et ne propose pas de correction.
Ne modifie aucun fichier.
