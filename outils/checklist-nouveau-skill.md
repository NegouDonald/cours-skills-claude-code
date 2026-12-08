# Liste de contrôle : un nouveau skill

À passer avant de considérer un skill comme terminé. Copie-la dans ta note de travail et coche au fur et à mesure.

## Avant d'écrire
- [ ] J'ai observé Claude **sans** skill sur cette tâche, et je sais ce qui ne va pas.
- [ ] Aucun skill existant ne couvre déjà ce besoin (`/skills`).
- [ ] Ce n'est pas plutôt un fait permanent (→ `CLAUDE.md`) ni une interdiction à garantir (→ permissions ou hook).

## L'en-tête
- [ ] Le dossier et le champ `name` portent le même nom : minuscules, chiffres et tirets, 64 caractères au plus.
- [ ] Ce nom n'est pas celui d'un skill intégré (`code-review`, `debug`, `verify`, `run`, `batch`, `loop`, `doctor`).
- [ ] La `description` dit **ce que fait** le skill, **quand** l'utiliser avec les mots réels, et **ce qui n'est pas concerné**.
- [ ] La description est à l'infinitif ou à la 3e personne, en moins de 1 024 caractères, sans `<` ni `>`.
- [ ] `argument-hint` entre crochets si le skill reçoit une cible ; entre guillemets s'il contient une virgule ou plusieurs crochets.
- [ ] `disable-model-invocation: true` si le skill agit hors de la conversation (déploiement, commit, envoi).
- [ ] `allowed-tools` limité à des commandes précises en lecture seule, ou absent.

## Le corps
- [ ] Chaque ligne change ce que Claude ferait sans elle.
- [ ] L'essentiel est en haut.
- [ ] `$ARGUMENTS` est écrit tel quel, à l'endroit où la valeur doit apparaître.
- [ ] Les règles de `CLAUDE.md` ne sont pas recopiées : une seule ligne y renvoie.
- [ ] Les commandes propres au projet ne sont pas codées en dur si le skill doit servir ailleurs : il renvoie à `CLAUDE.md`.
- [ ] Les limites sont écrites (ce que le skill ne doit pas faire).
- [ ] S'il modifie le code : un point d'arrêt avant de toucher au code de production.
- [ ] S'il vérifie quelque chose : « N'annonce jamais une vérification comme réussie si elle n'a pas été exécutée ».
- [ ] Le format du compte rendu est précisé.
- [ ] Moins de 500 lignes (en pratique, souvent moins de 80).

## Les fichiers annexes et les scripts
- [ ] Chaque annexe est désignée par `${CLAUDE_SKILL_DIR}/…`, avec le moment où il faut la lire.
- [ ] Un seul niveau de renvoi ; une table des matières au-delà d'une centaine de lignes.
- [ ] Les scripts sont exécutables (`chmod +x`), indépendants du dossier courant, avec des messages d'erreur utiles.
- [ ] Aucun secret dans le skill. Aucune injection `` !`…` `` qui afficherait des secrets.

## Les vérifications
- [ ] `python3 outils/verifier-skill.py <dossier>` : aucune erreur.
- [ ] Le skill apparaît dans `/skills` et se lance avec `/nom`.
- [ ] Tests de déclenchement : 3 phrases qui doivent le lancer, 2 qui ne doivent pas, chacune dans une nouvelle session.
- [ ] Comparaison avec et sans le skill sur au moins un scénario réel (voir [`grille-evaluation.md`](grille-evaluation.md)).
- [ ] Le skill est committé avec le projet (ou installé dans `~/.claude/skills/`).
