---
name: nouvelle-fonctionnalite
description: Analyse, planifie puis développe une nouvelle fonctionnalité en respectant l'architecture existante, avec validation du plan avant d'écrire le code. À utiliser quand on demande d'ajouter une fonctionnalité, un écran, une route d'API ou un comportement nouveau. Pas pour corriger un bug.
argument-hint: [description de la fonctionnalité]
---

Fonctionnalité demandée : $ARGUMENTS

## 1. Comprendre
- Reformule le besoin en deux ou trois phrases, en précisant ce qui est hors périmètre.
- S'il manque une information qui change la conception, pose toutes tes questions maintenant, en une seule fois.

## 2. Analyser l'existant
- Trouve une fonctionnalité semblable déjà présente et prends-la pour modèle : structure, nommage, gestion des erreurs, tests.
- Repère les fichiers à créer et à modifier.

## 3. Plan et point d'arrêt
Présente :
- les fichiers à créer ou à modifier, une ligne par fichier ;
- les changements de base de données éventuels, en appliquant la procédure de CLAUDE.md s'il y en a une ;
- les tests prévus ;
- les risques et les questions ouvertes.

Puis arrête-toi et attends mon accord avant d'écrire le code.

## 4. Développer
- Suis le plan validé. Si tu dois t'en écarter, explique pourquoi avant de le faire.
- Écris les tests prévus en même temps que le code.

## 5. Vérifier
Lance les vérifications indiquées dans CLAUDE.md (compilation, tests, style). N'annonce jamais une vérification comme réussie si elle n'a pas été exécutée.

## 6. Compte rendu
Ce qui a été fait, fichiers modifiés, vérifications et résultats, ce qui n'a pas pu être testé, décisions qui restent à prendre.

Les règles de CLAUDE.md s'appliquent pendant toute la tâche.
