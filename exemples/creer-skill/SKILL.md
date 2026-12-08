---
name: creer-skill
description: Aide à concevoir et écrire un nouveau skill Claude Code pour une tâche précise, en suivant des règles éprouvées, puis prépare ses tests de déclenchement. À lancer avec /creer-skill.
disable-model-invocation: true
argument-hint: [tâche que le skill doit couvrir]
---

Besoin exprimé : $ARGUMENTS

Avant d'écrire quoi que ce soit, lis `${CLAUDE_SKILL_DIR}/regles.md`.

## 1. Cadrer
Pose ces questions en une seule fois, sauf si la réponse est déjà claire :
- Quelle tâche précise ? Un exemple de demande réelle ?
- Le skill modifie-t-il quelque chose (code, commit, déploiement, message envoyé) ?
- Doit-il se lancer tout seul, ou seulement sur commande ?
- Que fait Claude aujourd'hui sans skill, et qu'est-ce qui ne va pas ?

Vérifie aussi :
- qu'aucun skill existant (`.claude/skills/`, `~/.claude/skills/`) ne couvre déjà ce besoin ;
- que l'information ne relève pas plutôt de CLAUDE.md (un fait vrai tout le temps) ou d'une règle de permissions (une interdiction à garantir).

## 2. Proposer
Présente, sans rien créer :
- le nom : minuscules, chiffres et tirets, 64 caractères au plus, différent des skills intégrés (code-review, debug, verify, run, batch, loop, doctor) ;
- la description : ce que fait le skill, quand l'utiliser avec les mots réels, ce qui n'est pas concerné, 1 024 caractères au plus, sans `<` ni `>` ;
- les réglages de l'en-tête et la raison de chacun ;
- le plan du corps et les fichiers annexes éventuels.

Puis arrête-toi et attends mon accord.

## 3. Écrire
- Pars de `${CLAUDE_SKILL_DIR}/modele.md`.
- Crée le skill dans `.claude/skills/<nom>/`, ou dans `~/.claude/skills/<nom>/` si je le demande.
- Garde le corps court : chaque ligne doit changer ce que Claude ferait sans elle.
- Rends les scripts exécutables.

## 4. Préparer les tests
Donne-moi un tableau de 5 phrases de test, à essayer chacune dans une nouvelle session, sans taper `/` : 3 qui doivent déclencher le skill, 2 qui ne doivent pas.
Si le skill est réservé au lancement manuel, donne plutôt 3 exemples d'appel avec `/`.
