---
name: analyse-bug
description: Diagnostique et corrige un bug signalé dans le code — erreur 500, exception, plantage, résultat incorrect, test qui échoue, comportement différent de l'attendu. À utiliser dès qu'un bug ou un symptôme est décrit, même si le skill n'est pas nommé. Pas pour ajouter une fonctionnalité ni pour un simple changement d'apparence.
argument-hint: [symptôme ou message d'erreur]
---

Bug signalé : $ARGUMENTS

## 1. Comprendre
- S'il manque une information essentielle (étapes pour reproduire, message d'erreur exact, comportement attendu), pose une question avant de continuer.
- Si le symptôme ressemble à un cas de `${CLAUDE_SKILL_DIR}/pieges.md`, lis ce fichier.

## 2. Reproduire
- Écris un test automatisé qui reproduit le bug et vérifie qu'il échoue. Imite le style du test existant le plus proche.
- Utilise les commandes de test indiquées dans CLAUDE.md. S'il n'y en a pas, cherche-les dans les fichiers du projet (package.json, pom.xml, build.gradle, pyproject.toml, Makefile…).
- Si tu ne peux pas reproduire le bug, dis-le et présente la cause comme une hypothèse.

## 3. Point d'arrêt
Présente la cause, les preuves (fichier et ligne) et la correction minimale envisagée.
Distingue les faits vérifiés des hypothèses.
Puis arrête-toi et attends mon accord avant de modifier le code de production. Le test de reproduction, lui, peut être écrit avant ce point d'arrêt.

## 4. Corriger et vérifier
- Corrige uniquement ce qui est nécessaire, sans refactorisation.
- Relance le test de l'étape 2 : il doit maintenant passer. Lance ensuite toute la suite de tests.
- N'annonce jamais un test comme réussi s'il n'a pas été exécuté.

## 5. Compte rendu
Problème, Cause, Correction, Vérifications, Limites.

Les règles de CLAUDE.md s'appliquent pendant toute la tâche.
