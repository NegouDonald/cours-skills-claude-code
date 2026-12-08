---
name: revue-avant-commit
description: Relit les changements en cours avant un commit et classe les problèmes par gravité, sans rien modifier. À lancer manuellement avec /revue-avant-commit.
disable-model-invocation: true
argument-hint: [point d'attention facultatif]
allowed-tools: Bash(git status *) Bash(git diff *) Bash(git log *)
disallowed-tools: Write Edit
---

## Fichiers modifiés
!`git status --short`

## Taille des changements
!`git diff HEAD --stat`

Point d'attention demandé (facultatif) : $ARGUMENTS

Relis les changements ci-dessus avant un commit.

1. Lis le diff complet avec `git diff HEAD`. Les fichiers nouveaux non suivis (marqués `??`) n'y apparaissent pas : lis-les directement. Lis aussi le code autour des passages modifiés quand c'est nécessaire.
2. Cherche en priorité : erreurs de logique, cas limites non gérés, failles de sécurité (données non validées, secrets, contrôles d'accès manquants), régressions possibles, tests manquants pour un comportement important.
3. Vérifie que les conventions de CLAUDE.md sont respectées.
4. Classe chaque problème : **Bloquant** (à corriger avant le commit), **Important**, **Mineur**.
5. Pour chaque problème : gravité, fichier et ligne, explication, correction proposée.
6. Sépare les problèmes confirmés des doutes à vérifier.

Ne modifie aucun fichier et ne committe rien.
Si aucun problème important n'est trouvé, dis-le, sans affirmer que le code est sans défaut.
