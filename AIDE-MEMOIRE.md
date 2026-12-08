# Aide-mémoire : les skills de Claude Code

## L'essentiel en 5 lignes
1. Un skill = un dossier `.claude/skills/<nom>/` avec un `SKILL.md` : en-tête YAML + corps Markdown.
2. Au démarrage, Claude ne voit que **nom + description**. Le corps est lu au lancement. Les annexes, seulement si le corps dit quand.
3. La **description** décide du déclenchement : ce que fait le skill + quand l'utiliser + ce qui n'est pas concerné.
4. Pour chaque ligne du corps : « Claude ferait-il autrement sans elle ? »
5. Un skill est une **consigne**. Ce qui doit tenir à coup sûr va dans les permissions, un hook ou le sandbox.

## Où le mettre
| Portée | Chemin |
|---|---|
| Projet (à committer) | `.claude/skills/<nom>/SKILL.md` |
| Personnel (tous les projets) | `~/.claude/skills/<nom>/SKILL.md` |
| Sous-projet | `<sous-dossier>/.claude/skills/<nom>/SKILL.md` |

Priorité en cas de même nom : entreprise > personnel > projet.

## Squelette
```markdown
---
name: nom-du-skill
description: [Ce que fait le skill]. À utiliser quand [mots réels]. Pas pour [hors périmètre].
argument-hint: [type de valeur]
---

[Ce que Claude doit produire.]

Cible : $ARGUMENTS

1. [Étape vérifiable]
2. [Étape vérifiable]
3. [Format de la réponse]

[Limites.] Les règles de CLAUDE.md s'appliquent.
```

## Champs de l'en-tête
| Champ | En bref |
|---|---|
| `name` | Nom de la commande (par défaut : nom du dossier). Minuscules, chiffres, tirets, ≤ 64 caractères |
| `description` | Quoi + quand + hors périmètre. ≤ 1 024 caractères. Pas de `<` `>` |
| `when_to_use` | Précisions de déclenchement, ajoutées à la description |
| `argument-hint` | Pense-bête : `[module]`. Entre guillemets si virgule ou plusieurs crochets |
| `arguments` | Arguments nommés : `[source, cible]` → `$source`, `$cible` |
| `disable-model-invocation` | `true` : seul toi lances le skill (déployer, committer, envoyer) |
| `user-invocable` | `false` : caché du menu `/`, seul Claude le lance |
| `allowed-tools` | Outils sans demande d'accord pendant le skill. Étroit : `Bash(git status *)` |
| `disallowed-tools` | Outils retirés pendant le skill : `Write Edit` |
| `context` / `agent` / `background` | `fork` + `Explore` + `false` : exécution dans un subagent, résultat attendu |
| `model` / `effort` | Modèle (`inherit`…) ; effort `low` → `max` |
| `paths` | Motifs de fichiers qui activent le skill |
| `hooks` / `shell` | Hooks propres au skill ; `bash` ou `powershell` pour l'injection |

⚠️ Un champ mal orthographié est ignoré sans message.

## Variables et injection
| Écriture | Devient |
|---|---|
| `$ARGUMENTS` | Tout le texte tapé après la commande |
| `$0`, `$1`… ou `$ARGUMENTS[0]`… | Le 1er, le 2e… argument (à partir de 0) |
| `$source` | Un argument nommé déclaré dans `arguments` |
| `${CLAUDE_SKILL_DIR}` | Le dossier du skill |
| `${CLAUDE_PROJECT_DIR}` | Le dossier du projet |
| `\$` | Un vrai signe dollar |
| `` !`commande` `` | Le résultat de la commande, exécutée **avant** que Claude lise le skill. Si elle échoue, le skill est annulé. Jamais de secrets |

## Qui peut lancer le skill
| Réglage | Toi `/` | Claude seul |
|---|---|---|
| *(rien)* | ✅ | ✅ |
| `disable-model-invocation: true` | ✅ | ❌ |
| `user-invocable: false` | ❌ | ✅ |

## Le bon mécanisme
| Besoin | Mécanisme |
|---|---|
| Vrai dans chaque session | `CLAUDE.md` |
| Vrai pour une partie du code | `.claude/rules/` avec `paths:` |
| Méthode pour une tâche | **Skill** |
| Interdiction garantie | Permissions `deny` / `ask` |
| Contrôle automatique à chaque événement | Hook |
| Capacité manquante | Serveur MCP |
| Tâche lourde à déléguer | Subagent ou `context: fork` |

## Commandes
| Commande | Effet |
|---|---|
| `/nom [arguments]` | Lance le skill |
| `/skills` | Liste les skills |
| `/reload-skills` | Recharge les skills |
| `/context`, `/doctor`, `/skill-doctor` | Coût en contexte, utilisation |
| `claude --debug` | Erreurs de lecture d'en-tête |
| `claude plugin validate .claude/skills` | Valide les en-têtes YAML |
| `python3 outils/verifier-skill.py <chemin>` | Vérifie selon les règles du cours |
| `outils/installer-skill.sh <skill> <projet>` | Installe un skill du dépôt |

## Tester
- **Déclenchement :** 3 phrases qui doivent lancer le skill, 2 qui ne doivent pas, une nouvelle session chacune.
- **Résultat :** même demande avec et sans skill. Pour l'essai « sans », déplace le dossier hors du projet. Même état de départ, aucun indice, plusieurs essais.

## Les 5 erreurs les plus fréquentes
1. Écrire la valeur à la place de `$ARGUMENTS`.
2. Une description vague, ou sans « quand ».
3. Recopier `CLAUDE.md` dans le skill.
4. Un skill qui modifie le code sans point d'arrêt.
5. Croire qu'un skill interdit quelque chose : seules les permissions, les hooks et le sandbox le garantissent.
