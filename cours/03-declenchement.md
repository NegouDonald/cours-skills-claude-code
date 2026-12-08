# 3. Le déclenchement : quand un skill se lance

> **Objectif :** écrire une description qui déclenche le skill sur les bonnes demandes, et seulement sur celles-là, et savoir le vérifier.

## 3.1 Deux façons de lancer un skill

| Qui le lance | Comment | Ce qui décide |
|---|---|---|
| Toi | Tu tapes `/nom-du-skill`, éventuellement suivi d'arguments | Toi |
| Claude | Ta demande correspond à la **description** du skill | La description |

Un skill bien écrit fonctionne des deux façons. Tu n'as pas à te souvenir de son nom : tu décris ton problème, et Claude sort la bonne fiche du classeur.

## 3.2 Écrire une bonne description

### La formule

> **[Ce que fait le skill]** + **[Quand l'utiliser, avec les mots que tu tapes vraiment]** + **[Ce qui n'est pas concerné]**

### Exemples

❌ Trop vague : Claude ne sait pas quand l'utiliser.
```yaml
description: Aide pour les bugs.
```

❌ À la première personne : la description est lue par Claude comme une information, pas comme une conversation.
```yaml
description: Je peux t'aider à corriger tes bugs.
```

✅ Précise, avec les symptômes réels et une limite :
```yaml
description: Diagnostique et corrige un bug du backend — erreur 500, exception, code HTTP inattendu, réponse d'API incorrecte. À utiliser dès qu'un de ces symptômes est signalé, même si le skill n'est pas nommé. Pas pour les problèmes d'affichage du frontend.
```

### Les règles

1. **Le cas d'usage principal en premier.** Si la description est raccourcie, c'est la fin qui disparaît.
2. **Les mots que tu tapes vraiment** : « erreur 500 », « 401 », « paiement bloqué », plutôt que « dysfonctionnement ».
3. **Ce qui n'est pas concerné.** Une phrase comme « Pas pour le frontend » évite les déclenchements à tort.
4. **À l'infinitif ou à la troisième personne** : « Diagnostique… », « Explique… ». Jamais « Je peux… » ni « Tu peux… ».
5. **1 024 caractères au plus.** Dans Claude Code, `description` et `when_to_use` réunis sont coupés au-delà de 1 536 caractères ; la limite de 1 024 garde le skill utilisable ailleurs.
6. **Pas de `<` ni de `>`** : Claude Code les affiche `&lt;` et `&gt;`. Écris les emplacements entre crochets : `[branche]`.

### Le champ `when_to_use`

Il ajoute des précisions à la suite de la description : phrases déclencheuses, exemples de demandes. Il compte dans la limite de 1 536 caractères.

```yaml
description: Diagnostique et corrige un bug du backend.
when_to_use: Quand une trace d'erreur Java est collée, quand une route renvoie 500, ou quand un test du backend échoue.
```

## 3.3 Contrôler qui peut lancer le skill

| Réglage dans l'en-tête | Toi avec `/` | Claude seul | Quand l'utiliser |
|---|---|---|---|
| *(aucun)* | ✅ | ✅ | Cas général |
| `disable-model-invocation: true` | ✅ | ❌ | Skills à effets de bord : déployer, committer, envoyer un message |
| `user-invocable: false` | ❌ | ✅ | Connaissances de fond que Claude applique seul, sans commande |

Avec `disable-model-invocation: true`, le skill est retiré de la liste que Claude voit. Mais le fichier reste un fichier ordinaire du dépôt : Claude peut encore l'ouvrir s'il tombe dessus. Ce réglage empêche le **lancement**, pas la **lecture**.

## 3.4 Limiter un skill à certains fichiers : `paths`

`paths` contient des motifs de fichiers, comme les règles de `.claude/rules/`. Le skill s'active quand Claude lit, modifie ou crée un fichier qui correspond.

```yaml
paths:
  - "frontend/src/**/*.jsx"
  - "frontend/src/**/*.js"
```

Les motifs sont relatifs au dossier principal de la session (en général, la racine du projet).

## 3.5 Masquer ou réduire un skill sans le modifier : `skillOverrides`

Dans un fichier de réglages, `skillOverrides` change la visibilité d'un skill sans toucher à son `SKILL.md` :

```json
{
  "skillOverrides": {
    "ancien-skill": "off",
    "skill-rarement-utile": "name-only"
  }
}
```

| Valeur | Effet |
|---|---|
| `"on"` | Normal |
| `"name-only"` | Listé sans sa description (économise de la place) |
| `"user-invocable-only"` | Seulement lançable par toi |
| `"off"` | Masqué partout |

Le menu `/skills` enregistre ces choix dans `.claude/settings.local.json`. Les skills des plugins ne sont pas concernés.

## 3.6 Tester le déclenchement

Une description se teste, elle ne se devine pas. Prépare **au moins 5 phrases** :

| Phrase | Le skill doit-il se charger ? |
|---|---|
| Une demande typique, avec les mots habituels | Oui |
| La même demande, formulée autrement | Oui |
| Une demande à la limite du périmètre | Oui |
| Une demande voisine qui ne le concerne pas | Non |
| Une demande sans rapport | Non |

**Méthode :**
1. Une **nouvelle session** par phrase, pour que les essais ne s'influencent pas.
2. Envoie la phrase **sans** taper `/`.
3. Regarde si le skill se charge. Claude Code l'indique dans la session ; en cas de doute, demande ensuite à Claude : « As-tu utilisé un skill ? Lequel ? »
4. Arrête la session dès que tu as la réponse.

Si un « oui » ne déclenche pas le skill, ou si un « non » le déclenche, **c'est la description qu'il faut corriger**, pas le corps.

Le modèle de tableau se trouve dans [`outils/grille-evaluation.md`](../outils/grille-evaluation.md).

## 3.7 Quand ça ne se déclenche pas comme prévu

**Le skill ne se déclenche pas :**
1. Vérifie que la description contient les mots que tu emploies naturellement.
2. Vérifie qu'il apparaît quand tu demandes « Quels skills sont disponibles ? ».
3. Teste `/nom-du-skill`. S'il fonctionne en manuel mais jamais seul, l'en-tête est peut-être mal formé : Claude Code charge alors le corps **sans** description. Lance `claude --debug` ou `claude plugin validate .claude/skills`.
4. Vérifie que `disable-model-invocation: true` n'est pas resté dans l'en-tête.

**Le skill se déclenche trop souvent :**
1. Rends la description plus précise et ajoute ce qui n'est pas concerné.
2. Si tu veux seulement le lancer toi-même, ajoute `disable-model-invocation: true`.

**Tu as beaucoup de skills :** Claude Code réserve à leur liste environ 1 % de la fenêtre de contexte. Si la liste déborde, les descriptions des skills les moins utilisés sont retirées : Claude ne voit plus que leur nom. Lance `/doctor` pour voir le coût de la liste, `/skill-doctor` pour repérer les skills inutiles, et passe les moins importants en `"name-only"`.

## À retenir

- La description décide de tout : ce que fait le skill, quand l'utiliser, ce qui n'est pas concerné.
- `disable-model-invocation: true` pour les skills qui agissent hors de la conversation.
- Une description se **teste** avec des phrases positives **et** négatives, chacune dans une nouvelle session.

---
⬅️ [2. L'anatomie](02-anatomie.md) · ➡️ [4. Arguments et contexte](04-arguments-et-contexte.md)
