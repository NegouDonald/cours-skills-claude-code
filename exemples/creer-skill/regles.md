# Règles pour écrire un skill

## Ce qu'est un skill
- Un dossier `.claude/skills/<nom>/` avec un `SKILL.md` : un en-tête YAML entre deux lignes `---`, puis un corps en Markdown.
- Au démarrage, Claude ne voit que le nom et la description de chaque skill. Le corps n'est lu que quand le skill est lancé. Les fichiers annexes ne sont lus que si le corps dit quand les lire.
- Un skill est une consigne, pas une garantie. Une interdiction qui doit tenir à coup sûr va dans les permissions (`.claude/settings.json`) ou dans un hook.

## L'en-tête
- `name` : minuscules, chiffres et tirets, 64 caractères au plus, sans `claude` ni `anthropic`. Égal au nom du dossier.
- `description` : ce que fait le skill + quand l'utiliser, avec les mots réels de l'utilisateur + ce qui n'est pas concerné. À l'infinitif ou à la troisième personne. 1 024 caractères au plus. Pas de `<` ni de `>` : utiliser des crochets.
- `argument-hint: [type de valeur]` si le skill reçoit une cible.
- `disable-model-invocation: true` si le skill agit hors de la conversation (déployer, committer, envoyer).
- `allowed-tools` : seulement des commandes sans danger, en lecture. Jamais `Bash(*)`.
- `context: fork` + `agent: Explore` pour une exploration qui lit beaucoup de fichiers, avec une tâche explicite.
- Un champ mal orthographié est ignoré sans message d'erreur.

## Le corps
1. Pour chaque ligne : « Claude ferait-il autrement sans elle ? » Sinon, la supprimer.
2. Ce qui a de la valeur : ce que Claude ne peut pas deviner (pièges du projet, bugs passés), une méthode imposée, des points d'arrêt, des critères de fin, un format de réponse, des limites.
3. Ne pas recopier CLAUDE.md : une seule ligne « Les règles de CLAUDE.md s'appliquent ».
4. Skills portables : la méthode dans le skill ; les commandes du projet restent dans CLAUDE.md (« Utilise les commandes de test indiquées dans CLAUDE.md »).
5. Un skill = une tâche. Écrire aussi ce qu'il ne doit pas faire.
6. L'essentiel en haut : après un résumé de la conversation, seul le début d'un skill est conservé.
7. Des consignes vérifiables et valables pour toute la tâche (« après chaque modification »).
8. Toujours les mêmes mots pour les mêmes notions. Rien de daté.
9. `$ARGUMENTS` s'écrit tel quel : c'est l'emplacement, pas la valeur.
10. Les fichiers du skill se désignent par `${CLAUDE_SKILL_DIR}/…`, avec un seul niveau de renvoi.
11. Un exemple de réponse dans `exemple.md` vaut mieux qu'une description du style voulu.
12. Skill qui modifie le code : point d'arrêt avant de toucher au code de production. « N'annonce jamais un test comme réussi s'il n'a pas été exécuté. »

## Les tests
- Déclenchement : 3 phrases qui doivent lancer le skill, 2 qui ne doivent pas, chacune dans une nouvelle session.
- Résultat : comparer avec et sans le skill sur les mêmes demandes. Pour l'essai sans, déplacer le dossier du skill hors du projet.
