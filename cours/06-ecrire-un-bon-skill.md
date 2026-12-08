# 6. Écrire un bon skill

> **Objectif :** savoir quoi mettre dans un skill, quoi laisser dehors, et comment écrire des instructions que Claude suit vraiment.

## 6.1 La question à poser pour chaque ligne

> **« Claude ferait-il autrement sans cette ligne ? »**

Si la réponse est non, supprime la ligne. Claude sait déjà déboguer, écrire des tests et lire du code. Chaque ligne inutile coûte du contexte et dilue les consignes importantes.

| ❌ Lignes sans valeur | ✅ Lignes qui changent le comportement |
|---|---|
| « Comprendre le problème avant de le corriger » | « Écris un test qui échoue **avant** de corriger » |
| « Respecter les conventions du projet » | « Prends pour modèle `VideoServiceTest` : Mockito, `@InjectMocks` » |
| « Être rigoureux » | « Distingue les faits vérifiés des hypothèses » |
| « Faire attention à la sécurité » | « Un 401 juste après un changement de mot de passe vient presque toujours de la révocation des jetons » |
| Les règles déjà présentes dans `CLAUDE.md` | Une seule ligne : « Les règles de CLAUDE.md s'appliquent » |

## 6.2 Ce qui donne de la valeur à un skill

1. **Ce que Claude ne peut pas deviner** : les pièges de ton projet, les bugs déjà rencontrés, les particularités de ton métier.
2. **Une méthode imposée** : un ordre d'étapes que Claude ne suivrait pas spontanément (reproduire avant de corriger, planifier avant de coder).
3. **Des points d'arrêt** : les moments où Claude doit s'arrêter et attendre ton accord.
4. **Des critères de fin** : ce qui doit être vrai avant d'annoncer « terminé ».
5. **Un format de réponse** : un compte rendu toujours structuré de la même façon, donc facile à relire.
6. **Des limites** : ce que le skill ne doit pas faire.

## 6.3 Skills portables : la méthode dans le skill, les faits dans `CLAUDE.md`

Pour qu'un skill serve dans **n'importe quel projet**, sépare :

| Dans le skill (portable) | Dans le `CLAUDE.md` du projet (spécifique) |
|---|---|
| La méthode : reproduire, tester, s'arrêter, rendre compte | Les commandes : `./mvnw test`, `npm run build`, `pytest` |
| Le format du compte rendu | La structure du projet |
| Les limites générales | Les règles impératives du projet |

Le skill renvoie simplement aux commandes du projet :

```markdown
Utilise les commandes de test indiquées dans CLAUDE.md. S'il n'y en a pas,
cherche-les dans les fichiers du projet (package.json, pom.xml, pyproject.toml, Makefile…).
```

C'est ainsi que les skills du dossier [`exemples/`](../exemples/) fonctionnent dans un projet Spring Boot comme dans un projet Django ou React. Le modèle de `CLAUDE.md` est dans [`modeles/CLAUDE.md`](../modeles/CLAUDE.md).

## 6.4 Un skill = une tâche

Un skill qui explique un module **et** cherche des failles **et** propose des corrections fait trois choses à moitié. Fais trois skills.

**Fixe aussi les limites.** Si le corps dit seulement quoi faire, Claude ajoute ce qu'il juge utile. Une ligne suffit souvent :

```markdown
Explique seulement : ne signale pas de problèmes et ne propose pas de correction.
```

## 6.5 Le degré de liberté

Adapte la précision des consignes au risque de la tâche :

| Liberté | Forme des consignes | Quand | Image |
|---|---|---|---|
| Élevée | Des objectifs en texte | Plusieurs bonnes approches possibles : explication, revue | Un champ ouvert |
| Moyenne | Des étapes, un modèle ou un script avec paramètres | Une méthode préférée, avec des variations acceptables : débogage, tests | Un chemin balisé |
| Faible | Des commandes exactes, « ne modifie pas la commande » | Opérations fragiles ou irréversibles : migration, déploiement | Un pont étroit au-dessus d'un ravin |

## 6.6 La structure recommandée du corps

```markdown
[Une phrase : ce que Claude doit produire.]

Cible : $ARGUMENTS

## 1. Comprendre
[Quelles questions poser si une information manque. Quand lire les annexes.]

## 2. [Étapes de travail]
[Les étapes, dans l'ordre, chacune vérifiable.]

## 3. Point d'arrêt
[Ce que Claude présente avant d'agir, puis : « Arrête-toi et attends mon accord. »]

## 4. Vérifier
[Les vérifications à lancer. « N'annonce jamais un test comme réussi s'il n'a pas été exécuté. »]

## 5. Compte rendu
[Le format : Problème, Cause, Correction, Vérifications, Limites.]

[Les limites : ce que le skill ne doit pas faire. Une ligne de renvoi à CLAUDE.md.]
```

Tous les skills n'ont pas besoin de toutes les sections. Un skill d'explication n'a ni point d'arrêt ni vérification.

## 6.7 Écrire des consignes que Claude suit

1. **Le plus important en haut.** Après un résumé automatique de la conversation, Claude Code ne garde parfois que le début d'un skill.
2. **Des consignes qui s'appliquent à toute la tâche.** « Lance les tests après chaque modification » tient mieux que « Lance les tests », car Claude ne relit pas le skill aux tours suivants.
3. **Des consignes vérifiables.** « Termine par un résumé de trois lignes maximum » plutôt que « Sois concis ».
4. **Une seule option par défaut.** Ne liste pas quatre bibliothèques possibles : donne la bonne, et le cas où en utiliser une autre.
5. **Toujours les mêmes mots.** Si tu écris « point d'arrêt », ne l'appelle pas ensuite « validation » puis « pause ».
6. **Rien de daté.** Pas de « depuis la version de mars… ». Un skill doit rester juste dans six mois.
7. **Les règles qui doivent tenir à coup sûr ne vont pas dans un skill.** Elles vont dans les permissions ou un hook (voir le [chapitre 7](07-skills-qui-agissent.md)).

## 6.8 Avant / après : un cas réel

**Version 1** — générique, et qui recopie `CLAUDE.md` :

```markdown
## 1. Comprendre le problème
- Identifier le comportement observé et le comportement attendu.
- Ne pas supposer la cause sans examiner les éléments disponibles.
## 4. Appliquer la correction
- Modifier uniquement les fichiers nécessaires.
## Limites
- Ne jamais lire les fichiers .env.
- Ne jamais committer sans demande explicite.
- … (six règles recopiées de CLAUDE.md)
```

Problèmes : Claude fait déjà tout cela ; les règles recopiées finiront par contredire `CLAUDE.md` ; rien ne l'oblige à reproduire le bug ; on ne sait pas s'il doit attendre ton accord avant de corriger.

**Version 2** — chaque ligne change le comportement :

```markdown
Bug signalé : $ARGUMENTS

## 1. Comprendre
- S'il manque une information essentielle, pose une question avant de continuer.
- Si le symptôme ressemble à un cas de `${CLAUDE_SKILL_DIR}/pieges.md`, lis ce fichier.

## 2. Reproduire
- Écris un test qui reproduit le bug et vérifie qu'il échoue.

## 3. Point d'arrêt
Présente la cause, les preuves (fichier et ligne) et la correction envisagée.
Distingue les faits vérifiés des hypothèses.
Puis arrête-toi et attends mon accord avant de modifier le code de production.

## 4. Corriger et vérifier
- Corrige uniquement ce qui est nécessaire.
- Relance le test : il doit maintenant passer.
- N'annonce jamais un test comme réussi s'il n'a pas été exécuté.

## 5. Compte rendu
Problème, Cause, Correction, Vérifications, Limites.

Les règles de CLAUDE.md s'appliquent.
```

Résultat observé : avec la version 2, Claude écrit le test avant de corriger, sépare faits et hypothèses, et s'arrête pour attendre l'accord. Sans skill, sur le même bug, il corrige directement.

## 6.9 La liste de contrôle

Avant de considérer un skill comme terminé, passe la liste de [`outils/checklist-nouveau-skill.md`](../outils/checklist-nouveau-skill.md), puis lance :

```bash
python3 outils/verifier-skill.py .claude/skills/mon-skill
```

## À retenir

- Pour chaque ligne : « Claude ferait-il autrement sans elle ? »
- La valeur d'un skill : ce que Claude ne peut pas deviner, une méthode, des points d'arrêt, des critères de fin, un format, des limites.
- La méthode dans le skill, les commandes du projet dans `CLAUDE.md`.
- Un skill = une tâche, avec ses limites écrites.

---
⬅️ [5. Fichiers annexes et scripts](05-annexes-et-scripts.md) · ➡️ [7. Les skills qui agissent](07-skills-qui-agissent.md)
