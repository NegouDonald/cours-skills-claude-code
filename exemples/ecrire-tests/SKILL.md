---
name: ecrire-tests
description: Écrit des tests automatisés pour un fichier, une fonction ou un comportement du projet, en suivant le style des tests existants, puis les exécute. À utiliser quand on demande d'ajouter, de compléter ou d'écrire des tests. Pas pour corriger un bug signalé.
argument-hint: [fichier ou fonction à tester]
---

Cible à tester : $ARGUMENTS

1. Trouve comment le projet teste déjà son code : dossier des tests, framework, style (doublures, données de test). Utilise les commandes de test de CLAUDE.md s'il y en a.
2. Avant d'écrire, liste les comportements à couvrir en dix lignes au plus : cas normal, cas limites (vide, nul, valeurs extrêmes), cas d'erreur.
3. Écris les tests en imitant le test existant le plus proche. Un test = un comportement, avec un nom qui le décrit.
4. Lance les nouveaux tests, puis toute la suite.
5. Si un test échoue parce que le code a un bug, ne corrige pas le code : signale le bug avec le test qui le prouve.

Ne modifie pas le code de production.
N'annonce jamais un test comme réussi s'il n'a pas été exécuté.

Compte rendu : tests ajoutés (fichier et nom), comportements couverts, résultats de l'exécution, comportements non couverts et pourquoi.
