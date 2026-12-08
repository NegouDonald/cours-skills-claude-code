---
name: nom-du-skill
description: À_REMPLACER — ce que fait le skill. À utiliser quand [situations, avec les mots que tu tapes vraiment]. Pas pour [ce qui n'est pas concerné].
argument-hint: [cible]
---

<!-- Modèle complet : une procédure, des annexes et un script.
     - Chaque annexe n'est lue que si le corps dit QUAND la lire.
     - Le script est exécuté : seul son résultat entre dans le contexte.
     - Pense à : chmod +x scripts/*.sh
     Supprime ces commentaires avant usage. -->

À_REMPLACER — une phrase qui dit ce que Claude doit produire.

Cible : $ARGUMENTS

## 1. Comprendre
- S'il manque une information essentielle, pose une question avant de continuer.
- À_REMPLACER — si [situation précise], lis `${CLAUDE_SKILL_DIR}/reference.md`.

## 2. Travailler
1. Lance `${CLAUDE_SKILL_DIR}/scripts/outil.sh $ARGUMENTS` pour obtenir À_REMPLACER.
2. À_REMPLACER — étape suivante.
3. À_REMPLACER — étape suivante.

## 3. Vérifier
- À_REMPLACER — la vérification à faire.
- N'annonce jamais une vérification comme réussie si elle n'a pas été exécutée.

## 4. Rendre compte
Pour la forme et la longueur, suis le modèle de `${CLAUDE_SKILL_DIR}/exemple.md`.

Les règles de CLAUDE.md s'appliquent.
