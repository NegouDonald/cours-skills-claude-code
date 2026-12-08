---
name: nom-du-skill
description: À_REMPLACER — ce que fait le skill (déployer, publier, migrer…). À lancer manuellement avec /nom-du-skill.
disable-model-invocation: true
argument-hint: [cible]
allowed-tools: Bash(git status *) Bash(git log *)
---

<!-- Modèle pour un skill qui agit hors de la conversation.
     - disable-model-invocation: true → seul toi peux le lancer.
     - allowed-tools : uniquement des commandes en lecture seule. Jamais Bash(*).
     - Ce qui doit être interdit à coup sûr va AUSSI dans .claude/settings.json.
     Supprime ces commentaires avant usage. -->

Cible : $ARGUMENTS

## 1. Vérifier les prérequis
- À_REMPLACER — branche attendue, état Git propre, tests passés…
- Si un prérequis manque, arrête-toi et explique ce qui manque.

## 2. Plan et point d'arrêt
Présente :
- ce qui va être fait, étape par étape ;
- les commandes exactes qui seront lancées ;
- comment revenir en arrière si ça échoue.

Puis arrête-toi et attends mon accord.

## 3. Exécuter
Lance exactement les commandes validées, dans l'ordre. Ne les modifie pas.
Si une commande échoue, arrête-toi immédiatement et rapporte l'erreur exacte, sans tenter de correction.

## 4. Vérifier
- À_REMPLACER — contrôle après exécution (statut, adresse, journal…).

## 5. Compte rendu
Ce qui a été fait, résultats des vérifications, ce qui reste à faire.

Les règles de CLAUDE.md s'appliquent.
