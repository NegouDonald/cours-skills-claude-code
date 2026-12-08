# Modèles à copier

Chaque modèle est un point de départ. Les passages à adapter sont marqués `À_REMPLACER` ou entre crochets, et les commentaires `<!-- … -->` expliquent quoi faire. Le vérificateur te signale tout ce qui reste à remplacer.

## Quel modèle choisir

| Modèle | Quand l'utiliser | Ce qu'il contient |
|---|---|---|
| [`skill-minimal/`](skill-minimal/SKILL.md) | Une tâche simple, sans information à transmettre | En-tête + étapes + limites |
| [`skill-avec-arguments/`](skill-avec-arguments/SKILL.md) | Tu veux préciser une cible à chaque appel : `/skill src/auth` | `argument-hint`, `$ARGUMENTS`, arguments nommés en commentaire |
| [`skill-complet/`](skill-complet/SKILL.md) | Une méthode avec documentation, modèle de réponse et script | `SKILL.md` + `reference.md` + `exemple.md` + `scripts/outil.sh` |
| [`skill-qui-agit/`](skill-qui-agit/SKILL.md) | Déployer, publier, migrer : une action hors de la conversation | `disable-model-invocation`, `allowed-tools` étroit, plan, point d'arrêt |
| [`skill-fork/`](skill-fork/SKILL.md) | Une exploration qui lit beaucoup de fichiers | `context: fork`, `agent: Explore`, `background: false` |
| [`CLAUDE.md`](CLAUDE.md) | Le fichier d'instructions permanentes d'un projet | Règles, structure, commandes, conventions |
| [`settings.json`](settings.json) | Les interdictions qui doivent tenir à coup sûr | Règles de permissions `deny` et `ask` |

## Utiliser un modèle de skill

```bash
# 1. Copier le modèle dans ton projet, sous le nom de ton futur skill
cp -r modeles/skill-avec-arguments ~/projets/mon-app/.claude/skills/explique-api

# 2. Adapter : champ name (= nom du dossier), description, corps.
#    Supprimer les commentaires <!-- --> et tous les À_REMPLACER.

# 3. Vérifier
python3 outils/verifier-skill.py ~/projets/mon-app/.claude/skills/explique-api
```

## Utiliser les fichiers de projet

```bash
# CLAUDE.md à la racine du projet
cp modeles/CLAUDE.md ~/projets/mon-app/CLAUDE.md

# Règles de permissions (relis-les avant : adapte-les à ton projet)
mkdir -p ~/projets/mon-app/.claude
cp modeles/settings.json ~/projets/mon-app/.claude/settings.json
```

Si `.claude/settings.json` existe déjà, **ne l'écrase pas** : ajoute les règles à la main dans la section `permissions` existante.
