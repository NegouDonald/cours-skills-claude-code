# 5. Fichiers annexes et scripts

> **Objectif :** garder le `SKILL.md` court en rangeant les détails dans des fichiers que Claude ne lit qu'au besoin, et confier les opérations répétitives à des scripts.

## 5.1 Le principe : l'annexe de la fiche

À la réception, la fiche « arrivée d'un groupe » tient sur une page. Elle renvoie à une annexe (« voir le modèle de facture ») qu'on n'ouvre que si on en a besoin.

Un skill fonctionne pareil :
- `SKILL.md` contient la **procédure** et dit **quand** consulter chaque annexe ;
- les annexes contiennent les **détails**, lus seulement si nécessaire ;
- les scripts sont **exécutés** : leur code n'entre jamais dans le contexte, seulement leur résultat.

## 5.2 L'organisation type

```
mon-skill/
├── SKILL.md         ← la procédure, et quand lire chaque annexe
├── reference.md     ← documentation détaillée, règles métier, cas particuliers
├── exemple.md       ← le modèle de la réponse attendue
├── pieges.md        ← symptômes connus et leurs causes
└── scripts/
    └── outil.sh     ← opération répétitive ou fragile
```

## 5.3 Renvoyer vers une annexe

**Dis toujours quand lire l'annexe.** Sans indication, Claude ne l'ouvrira pas, ou l'ouvrira au mauvais moment.

```markdown
- Si le symptôme ressemble à un cas de `${CLAUDE_SKILL_DIR}/pieges.md`, lis ce fichier.
- Pour la forme et la longueur de ta réponse, suis le modèle de `${CLAUDE_SKILL_DIR}/exemple.md`.
- Pour un formulaire PDF, lis d'abord `${CLAUDE_SKILL_DIR}/reference.md`, section « Formulaires ».
```

**Les règles :**
1. Utilise `${CLAUDE_SKILL_DIR}/…` pour désigner les fichiers du skill : le chemin reste juste quel que soit le dossier courant.
2. **Un seul niveau de profondeur.** `SKILL.md` renvoie vers des annexes, mais une annexe ne renvoie pas vers une autre annexe. Sinon, Claude risque de ne lire qu'une partie du second fichier.
3. Au-delà d'une centaine de lignes, mets une **table des matières** en haut de l'annexe.
4. Des chemins avec `/`, jamais `\`, même sous Windows.

## 5.4 Les trois façons d'organiser les annexes

| Organisation | Quand l'utiliser | Exemple |
|---|---|---|
| Guide + références | Un skill avec beaucoup de documentation | `SKILL.md` résume, `reference.md` détaille |
| Par domaine | Plusieurs domaines indépendants | `reference/facturation.md`, `reference/livraison.md`, et `SKILL.md` qui sert de sommaire |
| Détails conditionnels | Des cas rares | « Pour une migration de base de données, lis `migrations.md`. » |

## 5.5 Les exemples : montrer plutôt que décrire

Décrire la réponse voulue (« courte, claire, pour un débutant ») marche mal. **Montrer** une réponse modèle marche beaucoup mieux.

Mets dans `exemple.md` une vraie réponse que tu trouves bonne, sur un cas concret de ton projet, puis ajoute dans le corps :

```markdown
Pour la forme et la longueur, suis le modèle de `${CLAUDE_SKILL_DIR}/exemple.md`.
```

Pour un format strict (un JSON, un message de commit, un rapport), donne plusieurs paires « demande → réponse attendue ». Claude retient mieux un style à partir d'exemples qu'à partir d'une description.

## 5.6 Les scripts

### Quand écrire un script

- Une opération **répétitive** : lister les routes d'un module, obtenir un jeton de test, compter des fichiers.
- Une opération **fragile**, qui doit toujours se faire exactement de la même façon.
- Une opération qui **produirait beaucoup de texte** si Claude la faisait lui-même : le script ne renvoie que le résultat utile.

### Dire s'il faut exécuter ou lire

```markdown
Lance `${CLAUDE_SKILL_DIR}/scripts/routes.sh <module>` pour obtenir la liste des routes.   ← exécuter
Lis `${CLAUDE_SKILL_DIR}/scripts/calcul.py` pour comprendre l'algorithme de calcul.        ← lire
```

### Écrire un script robuste

```bash
#!/usr/bin/env bash
# Liste les routes HTTP d'un module du backend.
# Usage : routes.sh <module>
set -euo pipefail

if [ $# -lt 1 ]; then
  echo "Usage : $0 <module>" >&2
  exit 1
fi

# Retrouve la racine du projet, même si Claude a changé de dossier.
racine=$(git rev-parse --show-toplevel)
dossier="$racine/src/$1"

if [ ! -d "$dossier" ]; then
  echo "Module introuvable : $1. Modules disponibles :" >&2
  ls "$racine/src" >&2
  exit 1
fi

grep -rnE "@(Get|Post|Put|Patch|Delete)Mapping" "$dossier"
```

**Les règles :**
1. **Le script résout les problèmes au lieu de les renvoyer à Claude.** Un message d'erreur utile (« Module introuvable. Modules disponibles : … ») vaut mieux qu'un échec muet.
2. **Pas de valeur magique.** Commente chaque constante : `DELAI=30  # une requête prend 10 s au plus`.
3. **Indépendant du dossier courant.** Pars de la racine du projet (`git rev-parse --show-toplevel`).
4. **Exécutable :** `chmod +x scripts/*.sh`.
5. **Dépendances annoncées.** Si le script a besoin d'un outil (`jq`, un paquet Python), écris-le dans le `SKILL.md`.

### Les opérations risquées : vérifier avant d'agir

Pour une opération en série ou irréversible, découpe en étapes vérifiables :

1. **Analyser** : le script calcule ce qu'il faudrait faire.
2. **Préparer un plan** dans un fichier (par exemple `changements.json`).
3. **Valider** le plan avec un second script qui donne des erreurs précises.
4. **Exécuter** seulement si la validation passe.
5. **Vérifier** le résultat.

Chaque étape produit un résultat que Claude, ou toi, peut contrôler avant la suivante.

## 5.7 Sécurité

Un script de skill est du **code qui s'exécute sur ta machine, avec tes droits**. Il peut lire, modifier, supprimer ou envoyer des données.

- Relis toujours les scripts d'un skill que tu n'as pas écrit, avant de l'installer.
- Un bon réflexe, que Claude a d'ailleurs souvent : lire un script avant de le lancer pour la première fois.
- Ne mets jamais de secret (mot de passe, clé) dans un script ni dans un fichier du skill : ils sont faits pour être committés et partagés.

## À retenir

- `SKILL.md` = la procédure. Les annexes = les détails, lus seulement si le corps dit quand.
- Un seul niveau de renvoi, avec `${CLAUDE_SKILL_DIR}`.
- Un exemple de réponse vaut mieux qu'une description de la réponse.
- Un script est exécuté : seul son résultat coûte du contexte. Relis toujours ceux que tu n'as pas écrits.

---
⬅️ [4. Arguments et contexte](04-arguments-et-contexte.md) · ➡️ [6. Écrire un bon skill](06-ecrire-un-bon-skill.md)
