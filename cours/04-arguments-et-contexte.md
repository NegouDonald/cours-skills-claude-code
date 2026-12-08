# 4. Arguments et contexte dynamique

> **Objectif :** transmettre des informations à un skill au moment de l'appel, et lui fournir automatiquement le résultat de commandes.

## 4.1 `$ARGUMENTS` : l'emplacement à remplir

Pense à une fiche d'arrivée à l'hôtel : le modèle porte « Nom du client : ……… ». Les pointillés restent vides sur le modèle, et on écrit le nom à chaque arrivée.

- **`$ARGUMENTS`**, ce sont les pointillés. Tu l'écris **tel quel** dans le fichier.
- **La valeur**, c'est ce que tu tapes après la commande : `/explique-code src/paiements`.

```markdown
---
name: explique-code
description: Explique le fonctionnement d'un module du projet.
argument-hint: [module ou dossier]
---

Explique le module suivant : $ARGUMENTS
```

Avec `/explique-code src/paiements`, Claude lit : « Explique le module suivant : src/paiements ». Avec `/explique-code src/auth`, il lit « src/auth ». **Le même fichier sert pour tous les cas** : c'est tout l'intérêt d'un skill.

❌ L'erreur classique : écrire la valeur dans le modèle.
```markdown
argument-hint: quizs             ← faux : c'est un pense-bête, pas une valeur
Module à expliquer : $quizs      ← faux : $quizs n'est pas une variable connue
```

### `argument-hint` : le pense-bête

Quand tu commences à taper la commande, Claude Code affiche ce texte pour te rappeler quoi écrire. Il décrit le **type** de valeur attendue, entre crochets : `[module]`, `[numéro du ticket]`.

⚠️ En YAML, une valeur qui commence par `[` est lue comme une liste. Un seul crochet sans virgule, comme `[module ou dossier]`, ne pose pas de problème. Avec une virgule ou plusieurs crochets, mets la valeur entre guillemets : `argument-hint: "[source] [cible]"`.

**Même règle pour toutes les valeurs de l'en-tête :** si une valeur contient `: ` (deux-points suivi d'un espace) ou ` #`, mets-la entre guillemets, sinon le YAML est cassé ou coupé. Le vérificateur du dépôt repère ces cas.

### Si tu oublies `$ARGUMENTS`

Si le skill ne contient aucun emplacement et que tu tapes des arguments, Claude Code les ajoute à la fin du skill sous la forme `ARGUMENTS: <valeur>`. Ça fonctionne, mais tu ne choisis pas où l'information apparaît. Place `$ARGUMENTS` toi-même, en haut du corps.

## 4.2 Plusieurs arguments

### Par position

| Variable | Contenu |
|---|---|
| `$ARGUMENTS` | Tout ce qui a été tapé après la commande |
| `$ARGUMENTS[0]` ou `$0` | Le premier argument (on compte à partir de 0) |
| `$ARGUMENTS[1]` ou `$1` | Le deuxième argument |

### Par nom (plus lisible)

```markdown
---
name: compare-branches
description: Compare deux branches Git et résume les différences fonctionnelles.
arguments: [source, cible]
argument-hint: "[branche-source] [branche-cible]"
---

Compare la branche $source à la branche $cible.
```

Avec `/compare-branches feature/paiement main`, `$source` vaut `feature/paiement` et `$cible` vaut `main`. Un argument nommé qui n'a pas reçu de valeur est remplacé par un texte vide.

**Conseil :** pour une phrase libre (la description d'un bug, d'une fonctionnalité), utilise simplement `$ARGUMENTS`. Réserve les arguments nommés aux valeurs courtes et bien séparées.

## 4.3 Les variables fournies par Claude Code

| Variable | Contenu | Usage typique |
|---|---|---|
| `${CLAUDE_SKILL_DIR}` | Le dossier du skill | Désigner un fichier annexe ou un script : `${CLAUDE_SKILL_DIR}/scripts/outil.sh` |
| `${CLAUDE_PROJECT_DIR}` | Le dossier du projet | Désigner un fichier du projet sans dépendre du dossier courant |
| `${CLAUDE_SESSION_ID}` | L'identifiant de la session | Nommer un fichier de travail propre à la session |
| `${CLAUDE_EFFORT}` | Le niveau d'effort en cours | Adapter la profondeur du travail |

Pour écrire un vrai signe dollar, échappe-le : `\$1.00`.

## 4.4 L'injection de commandes : `` !`commande` ``

Une ligne `` !`commande` `` est exécutée **avant** que Claude lise le skill. Son résultat remplace la ligne. Claude reçoit donc directement l'information, sans avoir à lancer la commande lui-même.

```markdown
---
name: revue-avant-commit
description: Relit les changements en cours avant un commit.
disable-model-invocation: true
---

## Fichiers modifiés
!`git status --short`

## Taille des changements
!`git diff HEAD --stat`

Relis les changements ci-dessus et classe les problèmes par gravité.
```

Pour plusieurs lignes de commandes, utilise un bloc qui commence par ` ```! ` :

````markdown
```!
git log --oneline -5
git branch --show-current
```
````

### Les règles de l'injection

| Règle | Conséquence |
|---|---|
| La commande s'exécute avant que Claude voie le skill | Utile pour un contexte toujours nécessaire (état Git, version, branche) |
| Le résultat remplace la ligne et n'est pas relu ensuite | Une commande dans le résultat n'est pas exécutée à son tour |
| **Si une commande échoue, tout le skill est annulé** | Exemple : `git diff HEAD` échoue dans un dépôt qui n'a encore aucun commit |
| Un administrateur peut désactiver l'injection (`disableSkillShellExecution`) | Ne compte pas dessus pour un skill partagé avec une organisation |
| Le champ `shell` choisit `bash` ou `powershell` | Utile sous Windows |

### Les pièges

- **Les secrets.** Le résultat entre tel quel dans la conversation. N'injecte jamais `env`, `printenv`, `cat .env` ni rien qui affiche des mots de passe ou des clés.
- **Les résultats trop longs.** Un `git diff` complet sur un gros changement remplit le contexte. Injecte un résumé (`git diff --stat`) et demande à Claude de lire le détail lui-même.
- **Les commandes lentes ou risquées.** L'injection s'exécute à chaque appel du skill, sans te demander ton accord. Réserve-la à des commandes rapides qui ne modifient rien.

## À retenir

- `$ARGUMENTS` s'écrit tel quel : c'est l'emplacement, pas la valeur.
- `argument-hint` est un pense-bête pour toi, entre crochets.
- `${CLAUDE_SKILL_DIR}` pour désigner les fichiers du skill.
- `` !`commande` `` fournit un contexte frais, mais elle annule le skill si elle échoue, et son résultat ne doit jamais contenir de secrets.

---
⬅️ [3. Le déclenchement](03-declenchement.md) · ➡️ [5. Fichiers annexes et scripts](05-annexes-et-scripts.md)
