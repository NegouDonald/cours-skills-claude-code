# 2. L'anatomie d'un skill

> **Objectif :** savoir où placer un skill, comment est construit le fichier `SKILL.md`, et connaître tous les champs de l'en-tête.

## 2.1 La structure d'un dossier

Le plus petit skill possible :

```
.claude/skills/
└── explique-code/
    └── SKILL.md
```

Un skill complet :

```
.claude/skills/
└── analyse-bug/
    ├── SKILL.md          ← obligatoire : en-tête + instructions
    ├── pieges.md         ← annexe, lue seulement si besoin
    ├── exemple.md        ← modèle de la réponse attendue
    └── scripts/
        └── appel-api.sh  ← exécuté : seul son résultat entre dans le contexte
```

- Le fichier doit s'appeler exactement `SKILL.md`.
- Si l'en-tête ne précise pas de `name`, le nom du dossier devient le nom du skill.

## 2.2 Où placer un skill

| Portée | Emplacement | Pour qui | Usage conseillé |
|---|---|---|---|
| Projet | `.claude/skills/<nom>/SKILL.md` | Tous ceux qui travaillent sur le dépôt (à committer) | Méthodes propres au projet |
| Personnel | `~/.claude/skills/<nom>/SKILL.md` | Toi, dans tous tes projets | Méthodes générales : revue, tests… |
| Imbriqué | `<sous-dossier>/.claude/skills/<nom>/SKILL.md` | Un sous-projet, par exemple dans un monorepo | Chargé la première fois que Claude lit ou modifie un fichier de ce sous-dossier |
| Plugin | `<plugin>/skills/<nom>/SKILL.md` | Ceux qui installent le plugin | Distribuer un ensemble de skills |
| Entreprise | Défini par l'administrateur | Toute l'organisation | Standards imposés |

**En cas de noms identiques :** entreprise > personnel > projet.

**Conseil :** mets tes skills génériques (revue, tests, explication de code) en **personnel**. Mets les skills qui dépendent d'un projet dans ce **projet**, et committe-les avec le code.

## 2.3 Le fichier `SKILL.md`

Il a deux parties : l'**en-tête**, entre deux lignes `---`, et le **corps**, en Markdown.

```markdown
---
name: explique-code
description: Explique en français simple le fonctionnement d'un module ou d'un dossier du projet. À utiliser quand on demande comment fonctionne une partie du code.
argument-hint: [chemin ou nom du module]
---

Explique le code demandé à un développeur qui découvre le projet.

Cible : $ARGUMENTS

1. Liste les fichiers et le rôle de chacun en une phrase.
2. Décris le parcours principal des données.
3. Termine par un résumé de trois lignes maximum.

Ne modifie aucun fichier.
```

## 2.4 Référence complète des champs de l'en-tête

Tous les champs sont facultatifs. Seule la `description` est fortement recommandée.

⚠️ **Un champ mal orthographié est ignoré sans message d'erreur.** `disable-model-invokation` ne fera rien. Le vérificateur du dépôt (`outils/verifier-skill.py`) repère ces fautes.

| Champ | Rôle | Exemple |
|---|---|---|
| `name` | Nom de la commande `/` (par défaut : nom du dossier) | `name: analyse-bug` |
| `description` | Ce que fait le skill et quand l'utiliser. Claude s'en sert pour décider de le charger | voir le [chapitre 3](03-declenchement.md) |
| `when_to_use` | Précisions de déclenchement, ajoutées à la suite de la description | `when_to_use: Quand une trace d'erreur est collée dans la demande` |
| `argument-hint` | Pense-bête affiché quand tu tapes la commande | `argument-hint: [module]` |
| `arguments` | Arguments nommés, utilisables avec `$nom` | `arguments: [source, cible]` |
| `disable-model-invocation` | `true` : seul toi peux lancer le skill, Claude ne le lance plus de lui-même | `disable-model-invocation: true` |
| `user-invocable` | `false` : le skill disparaît du menu `/`, seul Claude le lance | `user-invocable: false` |
| `allowed-tools` | Outils que Claude peut utiliser sans te demander pendant le skill | `allowed-tools: Bash(git status *) Bash(git diff *)` |
| `disallowed-tools` | Outils retirés à Claude pendant le skill | `disallowed-tools: Write Edit` |
| `model` | Modèle utilisé pour ce tour (une valeur de `/model`, ou `inherit`) | `model: inherit` |
| `effort` | Niveau d'effort : `low`, `medium`, `high`, `xhigh` ou `max`, selon le modèle | `effort: high` |
| `context` | `fork` : exécute le skill dans un subagent séparé | `context: fork` |
| `agent` | Type de subagent avec `context: fork` : `Explore`, `Plan`, `general-purpose`, ou un agent de `.claude/agents/` | `agent: Explore` |
| `background` | Avec `context: fork` : `false` fait attendre le résultat (par défaut `true`) | `background: false` |
| `hooks` | Hooks actifs seulement pendant le skill (format de la documentation des hooks) | — |
| `paths` | Motifs de fichiers qui activent le skill | `paths: src/api/**` |
| `shell` | `bash` ou `powershell` pour l'injection de commandes | `shell: bash` |

Les listes (`arguments`, `allowed-tools`, `paths`…) s'écrivent au choix comme une chaîne séparée par des espaces ou comme une liste YAML :

```yaml
allowed-tools: Bash(git status *) Bash(git diff *)
# ou
allowed-tools:
  - Bash(git status *)
  - Bash(git diff *)
```

**Portabilité :** les skills existent aussi dans claude.ai et dans l'API. `name` et `description` y sont communs. Les autres champs sont propres à Claude Code : si tu réutilises un skill ailleurs, vérifie qu'ils y sont acceptés.

## 2.5 Règles de nommage

Claude Code accepte beaucoup de noms. Pour qu'un skill reste utilisable partout (claude.ai, API), suis la règle la plus stricte, celle du format ouvert des skills :
- uniquement des **minuscules, des chiffres et des tirets**, sans accents ;
- **64 caractères au plus** ;
- pas les mots `claude` ni `anthropic`.

Le nom doit dire la tâche : `analyse-bug`, `revue-avant-commit`, `ecrire-tests`. Évite les noms vagues comme `aide`, `outils`, `divers`.

⚠️ **Attention aux skills intégrés.** Claude Code fournit déjà des skills comme `/code-review`, `/debug`, `/verify`, `/run`, `/batch`, `/loop`, `/doctor` ou `/claude-api`. Un skill à toi qui porte le même nom **remplace** le skill intégré. Choisis un nom différent, sauf si tu veux vraiment le remplacer.

## 2.6 Le corps

- Du Markdown libre : des instructions adressées à Claude, à l'impératif (« Liste… », « Lance… »).
- **Le plus important en haut.** Après un résumé automatique de la conversation, Claude Code ne garde parfois que le début d'un skill.
- Moins de 500 lignes, c'est la recommandation officielle. En pratique, 20 à 80 lignes suffisent souvent.
- Le [chapitre 6](06-ecrire-un-bon-skill.md) explique quoi y mettre.

## 2.7 Les commandes utiles

| Commande | Effet |
|---|---|
| `/nom-du-skill [arguments]` | Lance le skill |
| `/skills` | Liste les skills disponibles (sans les skills intégrés) |
| `/reload-skills` | Recharge les skills si un nouveau n'apparaît pas |
| `/context` | Montre ce qui occupe le contexte, dont la liste des skills |
| `/skill-doctor` | Coût en contexte et utilisation de chaque skill |
| `/doctor` | Diagnostic général, dont le coût de la liste des skills |
| `claude --debug` | Affiche, entre autres, les erreurs de lecture d'un en-tête |
| `claude plugin validate .claude/skills` | Repère les en-têtes YAML invalides (Claude Code v2.1.233 ou plus récent) |

Tu peux aussi demander à Claude : « Quels skills sont disponibles ? »

## 2.8 La prise en compte des modifications

- Les skills créés, modifiés ou supprimés dans `~/.claude/skills/` et `.claude/skills/` sont pris en compte **pendant la session**. Si un nouveau skill n'apparaît pas, lance `/reload-skills`.
- En revanche, un skill **déjà lancé** dans la conversation n'est pas relu : Claude garde la version chargée. Après une modification, relance le skill, ou mieux, teste-le dans une **nouvelle session**.

## 2.9 Et les anciennes commandes `.claude/commands/` ?

C'est l'ancien format : un fichier Markdown = une commande `/`. Il fonctionne encore, mais un skill du même nom passe devant. Les skills font tout ce que faisaient les commandes, avec en plus les fichiers annexes et le déclenchement automatique. Pour tout nouveau travail, utilise des skills.

## À retenir

- Un skill = un dossier + un fichier `SKILL.md` (en-tête YAML + corps Markdown).
- Projet : `.claude/skills/`. Personnel : `~/.claude/skills/`.
- Un champ mal orthographié est ignoré en silence : vérifie tes en-têtes.
- Ne donne pas à tes skills le nom d'un skill intégré.

---
⬅️ [1. Comprendre](01-comprendre.md) · ➡️ [3. Le déclenchement](03-declenchement.md)
