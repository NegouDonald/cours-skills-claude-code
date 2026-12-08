# 1. Comprendre ce qu'est un skill

> **Objectif :** savoir expliquer ce qu'est un skill, comment Claude le charge, et quand choisir un skill plutôt qu'un autre mécanisme de Claude Code.

## 1.1 La définition

Un **skill** est un dossier qui contient un fichier `SKILL.md`. Ce fichier décrit **une méthode de travail pour une tâche précise** : expliquer un module, diagnostiquer un bug, relire les changements avant un commit…

Claude ne lit pas ce fichier en permanence. Il le charge **seulement quand la tâche se présente** :
- soit parce que tu l'appelles toi-même avec `/nom-du-skill` ;
- soit parce que ta demande correspond à la description du skill, et Claude le charge de lui-même.

## 1.2 L'image à retenir : la réception d'un hôtel

| À la réception | Dans Claude Code |
|---|---|
| Le règlement affiché derrière le comptoir, valable en permanence | `CLAUDE.md` |
| Le classeur des procédures (« arrivée d'un groupe », « client mécontent »). Le réceptionniste connaît le **titre** de chaque fiche et sort la bonne quand la situation se présente | Les **skills** : Claude connaît le nom et la description de chacun, et ouvre le bon quand il en a besoin |
| L'annexe d'une fiche (un modèle de facture), consultée seulement si nécessaire | Les **fichiers annexes** d'un skill : `reference.md`, `exemple.md`, `scripts/` |
| Le téléphone de la compagnie de taxis, le terminal de paiement | Les **outils** et les **serveurs MCP** : ce qui permet d'agir |

## 1.3 Les trois niveaux de chargement

C'est le mécanisme central des skills. Presque toutes les bonnes pratiques en découlent.

| Niveau | Contenu | Quand Claude le voit | Coût en contexte |
|---|---|---|---|
| 1 | Le `name` et la `description` de l'en-tête | En permanence, dès le début de la session | Quelques dizaines de mots par skill |
| 2 | Le corps du `SKILL.md` | Quand le skill est appelé, par toi ou par Claude | Tout le corps, qui reste ensuite dans la conversation |
| 3 | Les fichiers annexes et les scripts | Seulement si le corps y renvoie et que Claude en a besoin. Un script est **exécuté** : seul son résultat entre dans le contexte | Uniquement ce qui est lu |

**Conséquences pratiques :**
- Tu peux avoir beaucoup de skills sans encombrer Claude : au départ, il ne voit que leurs titres.
- La **description** est la partie la plus importante : c'est elle qui décide si le skill est utilisé.
- Le **corps** doit rester court et aller à l'essentiel. Les détails vont dans des fichiers annexes.

## 1.4 Skill ou autre chose ? Le bon mécanisme pour le bon besoin

Claude Code offre plusieurs mécanismes. Ils ne se remplacent pas : chacun répond à une question différente.

| Mécanisme | Question à laquelle il répond | Quand il agit | Exemple |
|---|---|---|---|
| `CLAUDE.md` | Qu'est-ce qui est vrai dans **chaque** session ? | Toujours chargé | Commandes de build et de test, structure du projet, règles impératives |
| `.claude/rules/` avec `paths:` | Quelle convention ne concerne qu'**une partie** du code ? | Quand Claude lit ou modifie les fichiers concernés | Conventions du frontend |
| **Skill** | Quelle **méthode** suivre pour **une tâche** précise ? | Quand la tâche se présente | Diagnostiquer un bug, relire avant un commit |
| Permissions (`settings.json`) | Qu'est-ce qui doit être **interdit** ou **soumis à ton accord**, quoi que Claude décide ? | Appliquées par Claude Code à chaque action | Interdire la lecture des `.env`, demander avant `git push` |
| Hooks | Quel **contrôle** doit s'exécuter **à coup sûr** à un moment précis ? | À chaque événement prévu | Formater un fichier après chaque modification |
| Serveur MCP | Quelle **capacité** manque à Claude ? | Ses outils sont disponibles pendant la session | Piloter un navigateur, interroger un service externe |
| Subagent | Quelle tâche lourde **déléguer** sans encombrer la conversation ? | Quand il est appelé | Explorer tout un dépôt et rendre un résumé |

### Règle de décision rapide

1. C'est un fait vrai tout le temps ? → `CLAUDE.md`
2. C'est vrai seulement pour certains fichiers ? → `.claude/rules/` avec `paths:`
3. C'est une procédure en plusieurs étapes pour une tâche précise ? → **skill**
4. Ça doit être garanti, même si Claude se trompe ? → permissions ou hook
5. Claude n'a pas l'outil pour le faire ? → serveur MCP, ou un outil en ligne de commande s'il en existe un

## 1.5 Ce qu'un skill n'est pas

- **Pas une barrière de sécurité.** Un skill, comme `CLAUDE.md`, est du contexte : Claude le suit en général, mais rien ne l'y oblige techniquement. Une interdiction qui doit tenir à coup sûr va dans les permissions ou dans un hook (voir le [chapitre 7](07-skills-qui-agissent.md)).
- **Pas une capacité.** Un skill qui décrit comment vérifier une page dans un navigateur ne donne pas de navigateur à Claude. Il lui faut un outil, par exemple un serveur MCP.
- **Pas un programme.** Un skill est d'abord du texte : des instructions que Claude suit. Il peut contenir des scripts, mais c'est en suivant ces instructions que Claude les lance. La seule exception est l'injection de commandes, vue au [chapitre 4](04-arguments-et-contexte.md).

## À retenir

- Un skill = une méthode pour une tâche, rangée dans un dossier avec un `SKILL.md`.
- Au démarrage, Claude ne voit que le nom et la description. Le corps n'est lu qu'à l'appel, les annexes seulement si besoin.
- Un skill dit **comment faire**. Il ne donne ni droits, ni outils, ni garanties.

---
➡️ Chapitre suivant : [2. L'anatomie d'un skill](02-anatomie.md)
