# 9. Notions avancées

> **Objectif :** connaître les réglages qui servent moins souvent mais rendent de grands services : subagents, budget de contexte, partage, monorepos, portabilité et liens avec MCP.

## 9.1 Exécuter un skill dans un subagent : `context: fork`

Avec `context: fork`, le skill ne s'exécute pas dans ta conversation mais dans un **subagent** séparé :
- le subagent reçoit le contenu du skill comme consigne ;
- il **ne voit pas** l'historique de ta conversation ;
- ta conversation ne reçoit que son **résultat résumé**.

```yaml
---
name: cartographie-projet
description: Explore le dépôt et rend une carte du projet.
disable-model-invocation: true
context: fork
agent: Explore
background: false
---

Explore ce dépôt sans rien modifier, puis rends :
1. ...
```

| Champ | Valeurs | Effet |
|---|---|---|
| `context` | `fork` | Exécute le skill dans un subagent |
| `agent` | `Explore`, `Plan`, `general-purpose` (par défaut), ou un agent de `.claude/agents/` | Choisit le type de subagent. `Explore` est fait pour lire et chercher sans modifier |
| `background` | `true` (par défaut) ou `false` | Avec `true`, le travail tourne en arrière-plan et son résultat arrive quand il est prêt. Avec `false`, ta conversation attend le résultat |

**Quand l'utiliser :** pour une tâche **explicite** qui lit beaucoup de fichiers (explorer un dépôt, faire un inventaire, chercher dans tout le code). Ta conversation reste légère : elle ne reçoit que le résumé.

**Quand ne pas l'utiliser :** pour un skill qui ne contient que des consignes générales (« respecte ces conventions »). Le subagent n'aurait aucune tâche à accomplir et ne rendrait rien d'utile.

## 9.2 Choisir le modèle et l'effort

```yaml
model: inherit     # ou une valeur acceptée par /model
effort: high       # low, medium, high, xhigh ou max, selon le modèle
```

Utile pour un skill qui demande beaucoup de raisonnement (audit, conception) ou, au contraire, pour une tâche simple et répétitive.

## 9.3 Des hooks propres à un skill

Le champ `hooks` déclare des hooks actifs **seulement pendant** le skill, par exemple un contrôle avant chaque modification de fichier. Le format est celui de la documentation des hooks de Claude Code. Pour un contrôle qui doit s'appliquer **toujours**, place plutôt le hook dans un fichier de réglages.

## 9.4 Skills et subagents

Un subagent défini dans `.claude/agents/` peut déclarer une liste de `skills` : le contenu complet de ces skills lui est fourni dès son démarrage. C'est utile pour un agent spécialisé (par exemple un agent de revue de sécurité) qui doit toujours appliquer la même méthode.

## 9.5 Le cycle de vie d'un skill dans la conversation

- Un skill lancé reste dans la conversation pour la suite. Claude **ne relit pas** le fichier aux tours suivants.
- Quand la conversation devient trop longue, Claude Code la résume. Il remet alors en place le dernier appel de chaque skill, mais **seulement les 5 000 premiers jetons** de chacun, et 25 000 jetons au total pour l'ensemble des skills.

**Conséquences :**
- Mets les consignes essentielles **en haut** du `SKILL.md`.
- Après un résumé, si Claude semble avoir oublié le skill, relance-le.

## 9.6 Le budget de la liste des skills

La liste des noms et descriptions occupe environ **1 % de la fenêtre de contexte**. Quand elle déborde, Claude Code retire les descriptions des skills les moins utilisés : Claude ne voit plus que leur nom, donc ne sait plus quand les lancer.

| Pour… | Faire… |
|---|---|
| Mesurer | `/doctor` (coût de la liste), `/context` (taille réelle), `/skill-doctor` (utilisation de chaque skill) |
| Libérer de la place | Passer les skills rarement utiles en `"name-only"` dans `skillOverrides`, ou les supprimer |
| Raccourcir | Mettre le cas d'usage principal en premier dans la description |
| Agrandir le budget | Réglage `skillListingBudgetFraction` (par exemple `0.02` pour 2 %) |

## 9.7 Partager ses skills

| Portée | Comment | Pour qui |
|---|---|---|
| Projet | Committer `.claude/skills/` avec le code | L'équipe du projet |
| Personnel | `~/.claude/skills/` | Toi, dans tous tes projets |
| Plugin | Un dossier `skills/` dans un plugin | Toute personne qui installe le plugin |
| Entreprise | Réglages gérés par l'administrateur | Toute l'organisation |

**Pense à committer** `CLAUDE.md`, `.claude/skills/` et `.claude/settings.json`. Ne committe pas `.claude/settings.local.json`, qui contient tes réglages personnels.

## 9.8 Monorepos et skills imbriqués

Dans un monorepo, chaque sous-projet peut avoir ses propres skills :

```
mon-monorepo/
├── .claude/skills/revue/              ← skill commun
├── apps/web/.claude/skills/deploy/    ← skill du frontend
└── apps/api/.claude/skills/deploy/    ← skill de l'API
```

- Claude Code charge les `.claude/skills/` du dossier de départ et de ses parents jusqu'à la racine du dépôt.
- Un `.claude/skills/` situé **plus bas** est chargé la première fois que Claude lit ou modifie un fichier de ce sous-dossier.
- Deux skills de même nom à des niveaux différents coexistent : le skill imbriqué s'appelle avec son chemin, par exemple `/apps/web:deploy`.

## 9.9 Portabilité : claude.ai et l'API

Les skills suivent un format ouvert : un dossier avec un `SKILL.md` fonctionne aussi dans claude.ai et dans l'API Claude.

- `name` et `description` sont communs à tous ; respecte alors les règles strictes : minuscules, chiffres et tirets, 64 caractères au plus pour le nom ; 1 024 caractères au plus pour la description.
- Les autres champs (`argument-hint`, `context`, `allowed-tools`…) sont propres à Claude Code : vérifie qu'ils sont acceptés ailleurs.
- Les scripts peuvent ne pas avoir les mêmes outils ni le même accès réseau dans les autres produits.

## 9.10 Skills et serveurs MCP

Un **serveur MCP** donne à Claude une **capacité** : piloter un navigateur, interroger une base, appeler un service. Un **skill** lui donne la **méthode** pour s'en servir.

Exemple : le serveur MCP Playwright permet d'ouvrir un navigateur. Un skill `verif-responsive` peut décrire la procédure : quelles pages ouvrir, à quelles largeurs, quoi vérifier, comment rendre compte.

Dans un skill, désigne un outil MCP par son **nom complet**. Dans Claude Code, ce nom a la forme `mcp__<serveur>__<outil>`, par exemple `mcp__playwright__browser_navigate`. Sans le nom complet, Claude peut se tromper d'outil quand plusieurs serveurs sont branchés. Le même nom complet sert dans `allowed-tools`.

## À retenir

- `context: fork` pour les tâches explicites qui lisent beaucoup : ta conversation ne reçoit que le résumé.
- Après un résumé de conversation, seul le début de chaque skill est conservé : l'essentiel en haut.
- Trop de skills = descriptions coupées : mesure avec `/doctor` et `/skill-doctor`.
- Committe `.claude/skills/`, `CLAUDE.md` et `.claude/settings.json`, pas `settings.local.json`.

---
⬅️ [8. Évaluer un skill](08-evaluer.md) · ➡️ [10. Dépannage](10-depannage.md)
