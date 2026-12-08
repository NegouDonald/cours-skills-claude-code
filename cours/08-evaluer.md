# 8. Évaluer un skill

> **Objectif :** savoir si un skill améliore vraiment le travail de Claude, et éviter les erreurs qui faussent une comparaison.

## 8.1 Pourquoi évaluer

Un skill **détecté** n'est pas forcément **utile**. Un compte rendu **bien présenté** n'est pas forcément **juste**. La seule façon de savoir ce que le skill apporte, c'est de comparer le travail de Claude **avec** et **sans** lui, sur les mêmes demandes.

## 8.2 La méthode en cinq étapes

C'est la méthode recommandée par Anthropic : on part des manques réels, pas de ce qu'on imagine.

1. **Sans skill d'abord.** Donne à Claude des tâches représentatives et note ce qui ne va pas : étapes oubliées, mauvais format, corrections sans accord…
2. **Écris au moins trois scénarios** qui testent ces manques, avec pour chacun les comportements attendus, vérifiables.
3. **Mesure le point de départ** : passe les scénarios sans skill.
4. **Écris le minimum d'instructions** qui comble les manques.
5. **Compare** avec le point de départ, puis améliore et recommence.

Exemple de scénario :

```markdown
### Scénario 2 — erreur 403 au téléchargement
Demande : « Un élève dont la demande a été validée reçoit une erreur 403 quand il clique sur Télécharger. »
Comportements attendus :
- [ ] trouve la cause et cite le fichier et la ligne
- [ ] écrit un test qui échoue avant de corriger
- [ ] s'arrête avant de modifier le code de production
- [ ] sépare les faits vérifiés des hypothèses
- [ ] rend un compte rendu Problème / Cause / Correction / Vérifications / Limites
```

## 8.3 Deux types de tests

| Test | Ce qu'il mesure | Comment |
|---|---|---|
| **Déclenchement** | La description charge-t-elle le skill sur les bonnes demandes, et seulement sur celles-là ? | 3 phrases qui doivent le déclencher, 2 qui ne doivent pas, chacune dans une nouvelle session (voir le [chapitre 3](03-declenchement.md#36-tester-le-déclenchement)) |
| **Résultat** | Le travail est-il meilleur avec le skill ? | Mêmes scénarios avec et sans skill, puis comparaison avec une grille |

La grille prête à remplir se trouve dans [`outils/grille-evaluation.md`](../outils/grille-evaluation.md).

## 8.4 Faire un vrai essai « sans skill »

**Déplace le dossier du skill hors du projet** pendant l'essai :

```bash
mv .claude/skills/analyse-bug ~/analyse-bug.bak     # avant l'essai sans skill
mv ~/analyse-bug.bak .claude/skills/analyse-bug     # après
```

N'utilise pas `disable-model-invocation: true` pour cela : il empêche le **lancement**, mais Claude peut encore **lire** le fichier `SKILL.md` s'il tombe dessus, ce qui fausse l'essai.

## 8.5 Tester sur un bug introduit volontairement

Pour évaluer un skill de débogage sur un bug que tu connais :

1. Assure-toi que `git status` est **propre** : committe ou mets de côté (`git stash`) tout le reste.
2. Crée une **branche jetable** : `git checkout -b exercice/evaluation`.
3. Introduis le bug, puis committe-le avec un **message neutre** (pas « bug volontaire »), si possible mélangé à un autre petit changement.
4. Fais les essais (avec, puis sans skill). Après chaque essai, remets le dépôt dans l'état exact du commit : `git restore .`, puis supprime les fichiers que Claude a créés (`git status` les montre).
5. Reviens sur ta branche de travail et supprime la branche jetable : `git branch -D exercice/evaluation`.

⚠️ La branche jetable ne doit **jamais** être fusionnée ni poussée.

## 8.6 Les erreurs qui faussent une comparaison

| Erreur | Ce qui se passe | Comment l'éviter |
|---|---|---|
| **Contamination entre essais** | Le second essai trouve le test ou les fichiers laissés par le premier, et en profite | Remettre le dépôt exactement dans le même état avant chaque essai |
| **Indice dans l'environnement** | Un message de commit (« bug volontaire »), un diff non committé ou un nom de fichier révèle la réponse | Message neutre, bug committé, rien d'autre en cours |
| **Fichier du skill encore présent** | Claude lit le `SKILL.md` même « désactivé » | Déplacer le dossier hors du projet |
| **Un seul essai** | Claude ne répond pas toujours de la même façon : un essai peut tomber par hasard | Répéter chaque scénario plusieurs fois (3 à 5) pour une vraie mesure |
| **Juger la forme** | Un compte rendu bien structuré cache un diagnostic faux | Vérifier les faits : le fichier, la ligne, le test |
| **Test sur un cas déjà documenté** | La réponse est dans `pieges.md` : on mesure le mécanisme, pas le diagnostic | Tester aussi sur des cas que le skill ne connaît pas |

## 8.7 Améliorer avec deux sessions

Une méthode efficace pour faire évoluer un skill :

- **Session A**, l'auteur : tu y écris et corriges le skill avec Claude.
- **Session B**, l'utilisateur : une **nouvelle** session, où le skill est utilisé sur une vraie tâche.

Observe la session B : étapes sautées, annexes jamais ouvertes, consignes ignorées. Rapporte ces faits précis dans la session A, corrige le skill, puis refais un essai dans une nouvelle session B.

## 8.8 Automatiser les évaluations

Le plugin officiel **skill-creator** automatise la boucle : il écrit des scénarios, lance chaque essai dans un contexte propre, compare avec et sans skill, et propose des améliorations de la description. Pour l'installer dans Claude Code :

```text
/plugin install skill-creator@claude-plugins-official
```

Puis demande par exemple : « Évalue mon skill analyse-bug avec skill-creator ».

## À retenir

- On évalue en comparant **avec** et **sans** skill, sur les mêmes scénarios.
- Deux tests : le déclenchement (phrases positives et négatives) et le résultat (grille).
- Chaque essai part du même état, sans indice, et le dossier du skill est retiré pour l'essai « sans ».
- Un essai donne une indication ; plusieurs essais donnent une mesure.

---
⬅️ [7. Les skills qui agissent](07-skills-qui-agissent.md) · ➡️ [9. Notions avancées](09-avance.md)
