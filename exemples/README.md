# Skills prêts à l'emploi

Ces skills fonctionnent dans **n'importe quel projet** (Spring Boot, Django, FastAPI, Laravel, React, Flutter…). Ils contiennent la **méthode** ; les commandes propres au projet sont lues dans son `CLAUDE.md` (voir [`modeles/CLAUDE.md`](../modeles/CLAUDE.md)).

| Skill | Ce qu'il fait | Lancement | Fichiers |
|---|---|---|---|
| [`explique-code`](explique-code/SKILL.md) | Explique un module, un dossier ou un fichier, sans rien modifier | Seul ou `/explique-code [cible]` | `exemple.md`, `scripts/lister-fichiers.sh` |
| [`analyse-bug`](analyse-bug/SKILL.md) | Reproduit un bug par un test, s'arrête pour validation, corrige, vérifie | Seul ou `/analyse-bug [symptôme]` | `pieges.md` à compléter |
| [`revue-avant-commit`](revue-avant-commit/SKILL.md) | Relit les changements en cours et classe les problèmes par gravité | `/revue-avant-commit` uniquement | Injection de `git status` et `git diff --stat` |
| [`ecrire-tests`](ecrire-tests/SKILL.md) | Écrit et exécute des tests dans le style du projet, sans toucher au code | Seul ou `/ecrire-tests [cible]` | — |
| [`nouvelle-fonctionnalite`](nouvelle-fonctionnalite/SKILL.md) | Analyse, plan validé par toi, développement, vérifications | Seul ou `/nouvelle-fonctionnalite [besoin]` | — |
| [`cartographie-projet`](cartographie-projet/SKILL.md) | Explore un dépôt dans un subagent et rend une carte + un brouillon de `CLAUDE.md` | `/cartographie-projet` uniquement | `context: fork`, `agent: Explore` |
| [`creer-skill`](creer-skill/SKILL.md) | T'aide à concevoir un nouveau skill selon les règles de ce cours | `/creer-skill [besoin]` uniquement | `regles.md`, `modele.md` |

## Installer

```bash
# Un ou plusieurs skills dans un projet
outils/installer-skill.sh exemples/analyse-bug exemples/revue-avant-commit ~/projets/mon-app

# Dans tes skills personnels (tous tes projets)
outils/installer-skill.sh exemples/creer-skill --perso
```

## Démarrer sur un nouveau projet

1. `outils/installer-skill.sh exemples/* ~/projets/mon-app`
2. Dans Claude Code, lance `/cartographie-projet`, puis corrige le brouillon et enregistre-le comme `CLAUDE.md`.
3. Copie [`modeles/settings.json`](../modeles/settings.json) dans `.claude/settings.json` et adapte les règles.
4. Complète `analyse-bug/pieges.md` au fil des bugs rencontrés.

## Adapter un skill

Les skills sont faits pour être modifiés. Les adaptations les plus utiles :
- **`analyse-bug`** : remplis `pieges.md` avec les vrais pièges de ton projet, et cite ton test modèle dans l'étape 2.
- **`explique-code`** : remplace `exemple.md` par une explication d'un module de ton projet que tu trouves bonne.
- **`revue-avant-commit`** : ajoute à l'étape 2 les erreurs fréquentes de ton équipe.

Après chaque modification : `python3 outils/verifier-skill.py <dossier-du-skill>`.
