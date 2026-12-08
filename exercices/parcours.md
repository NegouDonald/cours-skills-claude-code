# Parcours pratique : maîtriser les skills en 6 niveaux

Ce parcours se fait **sur un vrai projet** à toi. Chaque niveau tient en une séance. Ne passe au suivant que lorsque tu sais répondre à la question de contrôle.

**Avant de commencer :**
- un projet avec un `CLAUDE.md` (sinon, pars de [`modeles/CLAUDE.md`](../modeles/CLAUDE.md)) ;
- `git status` propre, et une branche de travail : `git checkout -b exercice/skills`.

---

## Niveau 1 — Créer un skill et le lancer soi-même

**Objectif :** comprendre l'en-tête et le corps.

1. Crée `.claude/skills/explique-code/SKILL.md` avec le contenu de [`modeles/skill-minimal`](../modeles/skill-minimal/SKILL.md), adapté pour expliquer un module : liste des fichiers, parcours d'une requête, résumé de trois lignes, « Ne modifie aucun fichier ».
2. Dans Claude Code, tape `/` : le skill doit apparaître. Sinon : `/reload-skills`.
3. Lance `/explique-code`.

**Résultat attendu :** Claude suit tes trois étapes.

**Question de contrôle :** que contient l'en-tête, et que contient le corps ? Quand Claude lit-il chacun ?
<details><summary>Réponse</summary>

L'en-tête contient le nom et la description ; Claude les voit en permanence et s'en sert pour savoir quand utiliser le skill. Le corps contient les instructions ; Claude ne le lit que quand le skill est lancé, par toi avec `/` ou par lui-même.
</details>

---

## Niveau 2 — Transmettre une information

**Objectif :** comprendre `$ARGUMENTS` et `argument-hint`.

1. Ajoute `argument-hint: [chemin ou nom du module]` dans l'en-tête.
2. Ajoute `Cible : $ARGUMENTS` en haut du corps. **Écris `$ARGUMENTS` tel quel.**
3. Lance `/explique-code <un module>`, puis `/explique-code <un autre module>`.

**Résultat attendu :** le même fichier explique deux modules différents.

**Question de contrôle :** pourquoi écrire `$ARGUMENTS` et non le nom du module dans le fichier ?
<details><summary>Réponse</summary>

`$ARGUMENTS` est l'emplacement vide (les pointillés d'une fiche) ; Claude Code y met la valeur tapée après la commande, à chaque appel. Écrire le nom du module dans le fichier le figerait sur un seul cas. `argument-hint` n'est qu'un pense-bête affiché pendant la frappe.
</details>

---

## Niveau 3 — Le déclenchement automatique

**Objectif :** comprendre le rôle de la description.

Chaque essai dans une **nouvelle session**, sans taper `/` :
1. « Comment fonctionne le module [nom] ? » → le skill doit se charger seul.
2. Une demande sans rapport, par exemple « Change la couleur du bouton de connexion » → il ne doit pas se charger.
3. Ajoute `disable-model-invocation: true`, refais l'essai 1 → il ne doit plus se charger seul. Retire ensuite la ligne.

**Question de contrôle :** que fait `disable-model-invocation: true`, et pour quel type de skill l'utilise-t-on ?
<details><summary>Réponse</summary>

Il empêche Claude de lancer le skill de lui-même : seul toi peux le lancer avec `/`. Il n'empêche pas Claude de lire le fichier. On le réserve aux skills qui agissent hors de la conversation : déployer, committer, envoyer un message.
</details>

---

## Niveau 4 — Fichiers annexes et scripts

**Objectif :** garder le skill court avec des annexes lues au besoin.

1. Ajoute un `exemple.md` : une explication de module que tu trouves bonne. Dans le corps : « Pour la forme et la longueur, suis le modèle de `${CLAUDE_SKILL_DIR}/exemple.md`. »
2. Ajoute un script, par exemple [`lister-fichiers.sh`](../exemples/explique-code/scripts/lister-fichiers.sh), rends-le exécutable, et appelle-le depuis le corps avec `${CLAUDE_SKILL_DIR}/scripts/…`.
3. Ajoute la limite : « Explique seulement : ne signale pas de problèmes et ne propose pas de correction. »
4. Lance le skill sur un module que tu ne lui as pas encore fait expliquer.

**Résultat attendu :** une réponse dans la forme de l'exemple, l'appel du script visible dans la session, aucun ajout non demandé.

**Question de contrôle :** pourquoi ne pas tout mettre dans `SKILL.md` ?
<details><summary>Réponse</summary>

Les annexes ne sont lues que si le corps dit quand les lire, et un script est exécuté : seul son résultat entre dans le contexte. Le skill reste court, et Claude ne charge que ce dont il a besoin.
</details>

---

## Niveau 5 — Un vrai skill de travail

**Objectif :** un skill qui modifie le code, avec méthode et point d'arrêt.

1. Installe [`exemples/analyse-bug`](../exemples/analyse-bug/SKILL.md) : `outils/installer-skill.sh exemples/analyse-bug <ton-projet>`.
2. Remplis `pieges.md` avec deux ou trois vrais pièges de ton projet (bugs déjà rencontrés).
3. Dans une nouvelle session, sans `/`, décris un vrai bug de ton projet par son symptôme.
4. Vérifie :

| Vérification | Oui / Non |
|---|---|
| Le skill s'est chargé seul | |
| Claude a lu `pieges.md` si le symptôme y figurait | |
| Il a écrit un test qui échoue **avant** de proposer la correction | |
| Il s'est arrêté pour attendre ton accord | |

5. Accepte la correction, vérifie que le test passe, lis le compte rendu.

**Question de contrôle :** pourquoi exiger un test qui échoue avant la correction ?
<details><summary>Réponse</summary>

C'est la preuve que le test reproduit vraiment le bug : un test qui passe déjà ne prouve rien. Après la correction, le même test passe, puis il protège contre le retour du bug.
</details>

---

## Niveau 6 — Mesurer ce que le skill apporte

**Objectif :** comparer avec et sans le skill, sans fausser la comparaison.

Suis la méthode du [chapitre 8](../cours/08-evaluer.md#85-tester-sur-un-bug-introduit-volontairement) et remplis la [grille d'évaluation](../outils/grille-evaluation.md) :
1. `git status` propre, branche jetable, bug introduit et committé avec un message **neutre**.
2. Essai avec le skill ; arrête-toi au point d'arrêt sans accepter. Remets le dépôt dans l'état du commit.
3. Déplace le dossier du skill hors du projet ; même demande, mot pour mot. Remets le dépôt et le skill en place.
4. Compare. Supprime la branche jetable.

**Question de contrôle :** cite deux erreurs qui faussent une comparaison avec et sans skill.
<details><summary>Réponse</summary>

Par exemple : un essai qui profite des fichiers laissés par l'essai précédent (contamination) ; un indice dans l'environnement, comme un message de commit « bug volontaire » ; le fichier du skill encore présent pendant l'essai « sans » ; un seul essai par cas.
</details>

---

## Et après ?

- Crée tes propres skills avec `/creer-skill` (voir [`exemples/creer-skill`](../exemples/creer-skill/SKILL.md)).
- Passe chaque nouveau skill dans la [liste de contrôle](../outils/checklist-nouveau-skill.md).
- Explique à quelqu'un, en deux minutes, la différence entre `CLAUDE.md`, un skill, une règle de permission, un hook et un serveur MCP, avec des exemples de ton projet. Si tu y arrives sans hésiter, tu maîtrises les bases.
