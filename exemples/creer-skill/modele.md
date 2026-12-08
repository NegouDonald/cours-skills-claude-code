# Modèle de départ pour un nouveau skill

Copier le bloc ci-dessous dans `.claude/skills/<nom>/SKILL.md`, puis :
- remplacer chaque passage entre crochets ;
- supprimer les sections inutiles (un skill d'explication n'a ni point d'arrêt ni vérification) ;
- supprimer les lignes d'en-tête inutiles.

```markdown
---
name: [nom-du-skill]
description: [Ce que fait le skill]. À utiliser quand [situations, avec les mots réels]. Pas pour [ce qui n'est pas concerné].
argument-hint: [type de valeur attendue]
---

[Une phrase : ce que Claude doit produire.]

Cible : $ARGUMENTS

## 1. Comprendre
- S'il manque une information essentielle, pose une question avant de continuer.
- Si [situation précise], lis `${CLAUDE_SKILL_DIR}/[annexe].md`.

## 2. [Travailler]
1. [Étape vérifiable.]
2. [Étape vérifiable.]

## 3. Point d'arrêt
Présente [ce que Claude a trouvé et ce qu'il compte faire].
Puis arrête-toi et attends mon accord avant de [action].

## 4. Vérifier
- [Vérification à lancer.]
- N'annonce jamais une vérification comme réussie si elle n'a pas été exécutée.

## 5. Compte rendu
[Rubriques du compte rendu.]

[Limites : ce que le skill ne doit pas faire.]
Les règles de CLAUDE.md s'appliquent.
```
