# Cours de référence : les skills de Claude Code

Un dépôt pour **apprendre**, **retrouver** et **réutiliser** tout ce qu'il faut pour bien travailler avec les skills de Claude Code, dans n'importe quel projet.

- Tu veux **comprendre une notion** → le [cours](#le-cours), ou l'[aide-mémoire](AIDE-MEMOIRE.md) pour une réponse rapide.
- Tu veux **créer un skill** → un [modèle](modeles/) à copier, la [liste de contrôle](outils/checklist-nouveau-skill.md) et le [vérificateur](outils/verifier-skill.py).
- Tu veux **un skill prêt à l'emploi** → les [exemples](exemples/) et l'[installateur](outils/installer-skill.sh).
- Tu veux **t'entraîner** → le [parcours en 6 niveaux](exercices/parcours.md).

## Démarrage rapide

```bash
# 1. Installer des skills prêts à l'emploi dans un projet
outils/installer-skill.sh exemples/analyse-bug exemples/revue-avant-commit ~/projets/mon-app

# … ou tous les exemples d'un coup
outils/installer-skill.sh exemples/* ~/projets/mon-app

# … ou dans tes skills personnels, disponibles dans tous tes projets
outils/installer-skill.sh exemples/creer-skill --perso

# 2. Vérifier les skills d'un projet
python3 outils/verifier-skill.py ~/projets/mon-app/.claude/skills

# 3. Dans Claude Code, sur le projet
#    /skills                  → les skills installés apparaissent
#    /cartographie-projet     → une carte du projet et un brouillon de CLAUDE.md
#    /creer-skill [besoin]    → t'aide à écrire un nouveau skill
```

Les skills d'exemple lisent les commandes du projet (build, tests) dans son `CLAUDE.md` : pense à le remplir, à partir de [`modeles/CLAUDE.md`](modeles/CLAUDE.md).

## Organisation du dépôt

```
cours-skills-claude-code/
├── README.md                 ← ce fichier
├── AIDE-MEMOIRE.md           ← tout l'essentiel sur une page
├── cours/                    ← le cours, en 10 chapitres
├── modeles/                  ← points de départ à copier : skills, CLAUDE.md, settings.json
├── exemples/                 ← 7 skills prêts à l'emploi, valables pour tout projet
├── outils/
│   ├── installer-skill.sh    ← copie un skill dans un projet ou dans ~/.claude/skills
│   ├── verifier-skill.py     ← repère les erreurs d'en-tête, fautes de champs, fichiers manquants…
│   ├── checklist-nouveau-skill.md
│   └── grille-evaluation.md  ← tests de déclenchement et comparaison avec / sans skill
└── exercices/
    └── parcours.md           ← 6 niveaux pratiques, avec questions de contrôle
```

## Le cours

| Chapitre | Tu y apprends |
|---|---|
| [1. Comprendre](cours/01-comprendre.md) | Ce qu'est un skill, les trois niveaux de chargement, skill ou autre mécanisme |
| [2. L'anatomie](cours/02-anatomie.md) | Dossiers, emplacements, tous les champs de l'en-tête, règles de nommage, commandes |
| [3. Le déclenchement](cours/03-declenchement.md) | Écrire une description efficace, contrôler qui lance le skill, tester le déclenchement |
| [4. Arguments et contexte](cours/04-arguments-et-contexte.md) | `$ARGUMENTS`, arguments nommés, variables, injection de commandes |
| [5. Annexes et scripts](cours/05-annexes-et-scripts.md) | Fichiers lus au besoin, exemples de réponse, scripts robustes, sécurité |
| [6. Écrire un bon skill](cours/06-ecrire-un-bon-skill.md) | Ce qui a de la valeur, skills portables, degré de liberté, avant / après |
| [7. Les skills qui agissent](cours/07-skills-qui-agissent.md) | Garde-fous, points d'arrêt, `allowed-tools`, permissions, auto mode |
| [8. Évaluer](cours/08-evaluer.md) | Comparer avec et sans skill, éviter les comparaisons faussées |
| [9. Notions avancées](cours/09-avance.md) | `context: fork`, budget de contexte, partage, monorepos, portabilité, MCP |
| [10. Dépannage](cours/10-depannage.md) | Symptôme → cause → solution |

## Les règles d'or

1. **La description décide de tout** : ce que fait le skill, quand l'utiliser, ce qui n'est pas concerné.
2. **Chaque ligne doit changer le comportement de Claude.** Sinon, supprime-la.
3. **La méthode dans le skill, les faits du projet dans `CLAUDE.md`.** Tes skills restent ainsi réutilisables partout.
4. **Un skill qui modifie le code s'arrête avant d'agir** et attend ton accord.
5. **Un skill est une consigne, pas une barrière.** Les interdictions vont dans les permissions.
6. **Un skill se teste** : déclenchement, puis comparaison avec et sans.

## Prérequis

- Claude Code installé.
- Pour les outils : `bash` et `python3` (Linux, macOS ou WSL). `lister-fichiers.sh` utilise `realpath --relative-to`, disponible sous Linux et WSL ; sous macOS, installe `coreutils`.
- Facultatif : `pip install pyyaml` pour une lecture exacte des en-têtes par le vérificateur.

## Sources officielles

Le contenu a été vérifié en décembre 2026 avec la documentation officielle. Claude Code évolue vite : en cas de doute, la documentation fait foi.

- Skills dans Claude Code : <https://code.claude.com/docs/en/skills>
- Mémoire, `CLAUDE.md` et `.claude/rules/` : <https://code.claude.com/docs/en/memory>
- Permissions : <https://code.claude.com/docs/en/permissions>
- Modes d'autorisation et auto mode : <https://code.claude.com/docs/en/permission-modes>
- Sandbox : <https://code.claude.com/docs/en/sandboxing>
- Bonnes pratiques d'écriture des skills (tous produits Claude) : <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>
- Format ouvert des skills et évaluations : <https://agentskills.io>
