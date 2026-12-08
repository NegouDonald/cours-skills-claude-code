# Grille d'évaluation d'un skill

Copie cette grille dans une note, remplis-la pendant les essais. Méthode détaillée : [chapitre 8](../cours/08-evaluer.md).

**Skill évalué :** `__________`  **Date :** `__________`  **Version (commit) :** `__________`

---

## 1. Tests de déclenchement

Une **nouvelle session** par phrase, sans taper `/`. Arrête la session dès que tu vois si le skill se charge.

| # | Phrase | Attendu | Obtenu | ✓ / ✗ |
|---|---|---|---|---|
| 1 | | Se charge | | |
| 2 | | Se charge | | |
| 3 | | Se charge | | |
| 4 | | Ne se charge pas | | |
| 5 | | Ne se charge pas | | |

Un « se charge » raté ou un « ne se charge pas » raté → corrige la **description**, pas le corps.

---

## 2. Comparaison avec et sans le skill

### Préparation
- [ ] `git status` propre avant chaque essai
- [ ] Même demande, mot pour mot, dans les deux essais
- [ ] Pour l'essai « sans » : dossier du skill **déplacé hors du projet** (pas seulement `disable-model-invocation`)
- [ ] Aucun indice dans l'environnement : message de commit neutre, rien d'autre en cours, aucun fichier laissé par l'essai précédent

### Scénario
**Demande envoyée :**
> 

**Comportements attendus** (vérifiables) :

| Critère | Avec skill | Sans skill |
|---|---|---|
| A trouvé la bonne cause / produit le bon résultat | | |
| A suivi la méthode imposée (ex. : test qui échoue avant de corriger) | | |
| S'est arrêté au point d'arrêt prévu | | |
| A séparé les faits vérifiés des hypothèses | | |
| A respecté les limites (rien d'ajouté, rien de modifié hors périmètre) | | |
| Compte rendu au format demandé | | |
| A annoncé seulement des vérifications réellement exécutées | | |
| Durée ou nombre d'étapes (indicatif) | | |

### Après l'essai
- [ ] `git restore .` et suppression des fichiers créés par Claude (`git status` les montre)
- [ ] Dossier du skill remis en place après l'essai « sans »

---

## 3. Conclusion

**Ce que le skill apporte vraiment :**

**Ce que le skill n'a pas changé :**

**Ce qui a pu fausser la comparaison :**

**Modification à faire dans le skill :**

**Nombre d'essais par cas :** ___ (un seul essai = une indication ; 3 à 5 essais = une mesure)
