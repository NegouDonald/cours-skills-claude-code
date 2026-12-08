# 7. Les skills qui agissent

> **Objectif :** concevoir sans risque un skill qui modifie du code, committe, déploie ou contacte un service, et savoir ce qui protège vraiment ton projet.

## 7.1 Lire ou agir

| Type de skill | Exemples | Risque |
|---|---|---|
| Lecture seule | Expliquer, relire, cartographier | Faible : au pire, une mauvaise réponse |
| Modifie le dépôt | Corriger un bug, écrire des tests, développer une fonctionnalité | Moyen : du code faux, mais annulable avec Git |
| Agit hors de la conversation | Committer, pousser, déployer, migrer une base, envoyer un message | Élevé : parfois irréversible, parfois en production |

Plus le risque monte, plus le skill a besoin de garde-fous.

## 7.2 Les quatre garde-fous d'un skill

### 1. Le lancement manuel : `disable-model-invocation: true`

Pour tout skill qui agit **hors de la conversation** (déploiement, commit, envoi de message), c'est toi qui décides du moment :

```yaml
disable-model-invocation: true
```

Claude ne lancera jamais ce skill de lui-même, même si ta demande ressemble à sa description.

### 2. Le point d'arrêt

Pour un skill qui **modifie le code**, Claude présente d'abord ce qu'il compte faire, puis attend :

```markdown
## Point d'arrêt
Présente la cause, les preuves et la correction envisagée.
Puis arrête-toi et attends mon accord avant de modifier le code de production.
```

C'est le garde-fou qui fait le plus de différence en pratique. Sur un même bug, testé avec et sans skill, Claude sans skill a corrigé directement ; avec le skill, il s'est arrêté pour attendre l'accord.

### 3. Des outils autorisés étroits : `allowed-tools`

`allowed-tools` permet à Claude d'utiliser certains outils **sans te demander** pendant le skill. Garde la liste étroite, limitée aux commandes sans danger :

```yaml
allowed-tools: Bash(git status *) Bash(git diff *) Bash(git log *)
```

❌ Jamais `Bash(*)` ni une commande qui modifie, pousse ou supprime.

À l'inverse, `disallowed-tools` **retire** des outils pendant le skill. Pour un skill de revue qui ne doit rien modifier :

```yaml
disallowed-tools: Write Edit
```

### 4. Vérifier avant d'agir, pour les opérations irréversibles

Découpe en étapes contrôlables : **analyser → préparer un plan → valider le plan → exécuter → vérifier** (voir le [chapitre 5](05-annexes-et-scripts.md#les-opérations-risquées--vérifier-avant-dagir)).

## 7.3 Ce qu'un skill ne peut pas garantir

Un skill, comme `CLAUDE.md`, est une **consigne**. Claude la suit presque toujours, mais rien ne l'y oblige techniquement. Une conversation trop longue peut aussi lui faire oublier une consigne.

**Ce qui doit tenir à coup sûr va dans les mécanismes appliqués par Claude Code lui-même :**

| Tu veux… | Consigne (peut être oubliée) | Protection réelle |
|---|---|---|
| Que les fichiers de secrets ne soient jamais lus | « Ne lis jamais les `.env` » | Règle de permission `deny` |
| Que rien ne soit poussé sans toi | « Ne pousse pas sans demande » | Règle de permission `ask` |
| Qu'aucune commande ne parte sur le serveur | « Aucune commande sur le serveur » | Règle de permission `deny` |
| Qu'un contrôle s'exécute à chaque modification | « Lance le formateur après chaque modification » | Hook |
| Qu'aucun programme ne puisse lire certains fichiers | — | Sandbox |

## 7.4 Les règles de permissions

Elles se placent dans `.claude/settings.json` (partagé avec le projet) ou `.claude/settings.local.json` (personnel, à ne pas committer). Un modèle prêt à copier se trouve dans [`modeles/settings.json`](../modeles/settings.json) :

```json
{
  "permissions": {
    "deny": [
      "Read(**/.env*)",
      "Read(!.env.example)",
      "Edit(**/.env*)",
      "Bash(ssh *)",
      "Bash(scp *)"
    ],
    "ask": [
      "Bash(git commit *)",
      "Bash(git push *)"
    ]
  }
}
```

**La traduction :** dans `CLAUDE.md`, « jamais » devient `deny` ; « seulement si je le demande » devient `ask`.

| Règle | Effet |
|---|---|
| `deny` | Refusé, dans **tous** les modes, y compris le mode qui saute les autorisations |
| `ask` | Claude Code te demande ton accord à chaque fois, même en auto mode |
| `allow` | Autorisé sans question |

L'ordre de priorité est : `deny`, puis `ask`, puis `allow`. Une règle `allow` ne peut pas faire d'exception à une règle `deny`.

La ligne `Read(!.env.example)` est une exception : elle laisse lire le fichier d'exemple, qui ne contient pas de vrais secrets.

### Les limites à connaître

- **Une règle `Bash` compare le texte de la commande.** `Bash(git push *)` bloque `git push origin main`, mais pas `git -C . push`. Pour un vrai verrou, ajoute une protection côté serveur, par exemple la protection de la branche `main` sur GitHub.
- **Une règle `Read` couvre l'outil de lecture de Claude et les commandes de lecture qu'il reconnaît** (`cat`, `head`, `tail`, `sed`, `tee`), mais pas un programme quelconque comme `python3 -c "print(open('.env').read())"`. Pour bloquer tous les programmes, il faut le **sandbox**, qui applique les limites au niveau du système.
- **Teste tes règles sur un fichier leurre**, jamais sur un vrai secret : crée un `.env.canary` sans secret, et demande explicitement à Claude d'essayer de le lire de plusieurs façons. Tu dois voir un message de refus de Claude Code, pas une phrase de Claude.

### L'auto mode

En auto mode, un classifieur valide les actions à ta place. Par défaut, il laisse passer un push vers la branche principale du dépôt : il ne sait pas que, chez toi, ce push part peut-être en production. Une règle `ask` sur `git push` garde ton accord obligatoire, quel que soit le mode.

## 7.5 Le modèle d'un skill qui agit

Le modèle complet est dans [`modeles/skill-qui-agit/SKILL.md`](../modeles/skill-qui-agit/SKILL.md). En résumé :

```markdown
---
name: deploiement-preprod
description: Prépare et lance le déploiement sur l'environnement de préproduction. À lancer manuellement avec /deploiement-preprod.
disable-model-invocation: true
allowed-tools: Bash(git status *) Bash(git log *)
---

## 1. Vérifier les prérequis
[branche, état Git, tests]

## 2. Plan et point d'arrêt
Présente ce qui va être déployé et les commandes exactes. Attends mon accord.

## 3. Exécuter
Lance exactement les commandes validées, dans l'ordre. Ne modifie pas les commandes.

## 4. Vérifier
[contrôles après exécution]

## 5. Compte rendu
```

## À retenir

- Skill qui agit hors de la conversation → `disable-model-invocation: true`.
- Skill qui modifie le code → un point d'arrêt avant de toucher au code de production.
- `allowed-tools` étroit, `disallowed-tools` pour retirer ce qui ne doit pas servir.
- Un skill est une consigne. Ce qui doit tenir à coup sûr va dans les permissions, les hooks ou le sandbox.

---
⬅️ [6. Écrire un bon skill](06-ecrire-un-bon-skill.md) · ➡️ [8. Évaluer un skill](08-evaluer.md)
