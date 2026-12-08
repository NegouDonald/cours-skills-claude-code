# 10. Dépannage

> **Objectif :** retrouver vite la cause d'un problème courant avec un skill.

## 10.1 Tableau des symptômes

| Symptôme | Causes probables | Que faire |
|---|---|---|
| `/mon-skill` n'est pas reconnu | Le fichier ne s'appelle pas exactement `SKILL.md` ; mauvais dossier ; nom refusé par Claude Code (espaces multiples, `<` ou `>`, caractères invisibles) | Vérifie le chemin `.claude/skills/<nom>/SKILL.md`, puis lance `/reload-skills` et `/skills` |
| Le skill marche avec `/` mais ne se lance jamais seul | En-tête YAML mal formé (Claude Code charge alors le corps **sans** description) ; `disable-model-invocation: true` resté dans l'en-tête ; description trop vague | `claude plugin validate .claude/skills`, `claude --debug`, puis réécris la description (chapitre 3) |
| Le skill se lance sur des demandes qui ne le concernent pas | Description trop large | Rends-la plus précise et ajoute « Pas pour… » ; ou `disable-model-invocation: true` |
| Un champ de l'en-tête n'a aucun effet | Faute d'orthographe dans le nom du champ (ignoré en silence) ; mauvaise valeur | `python3 outils/verifier-skill.py <dossier>` |
| Claude suit le skill au début, puis l'oublie | Consigne formulée pour une seule étape ; conversation résumée | Formule la consigne pour toute la tâche (« après **chaque** modification ») ; relance le skill ; mets l'essentiel en haut |
| Claude saute une règle qui doit **toujours** être respectée | Un skill est une consigne, pas une garantie | Transforme la règle en permission ou en hook (chapitre 7) |
| Claude ajoute des choses non demandées | Le corps dit quoi faire mais pas ce qu'il ne faut pas faire | Ajoute une limite : « Explique seulement… », « Ne modifie aucun fichier » |
| Les réponses sont trop longues ou dans un style différent à chaque fois | Aucun modèle de réponse | Ajoute un `exemple.md` et renvoie-y (chapitre 5) |
| Une annexe n'est jamais lue | Le corps ne dit pas **quand** la lire ; renvoi sur deux niveaux | « Si [situation], lis `${CLAUDE_SKILL_DIR}/fichier.md` » ; un seul niveau de renvoi |
| Le script ne s'exécute pas | Pas exécutable ; chemin relatif faux ; dossier courant différent | `chmod +x` ; `${CLAUDE_SKILL_DIR}/scripts/…` ; racine via `git rev-parse --show-toplevel` |
| Le skill est annulé dès son lancement | Une commande injectée `` !`…` `` a échoué (par exemple `git diff HEAD` sans aucun commit) | Teste la commande dans un terminal ; choisis une commande qui ne peut pas échouer |
| `<branche>` s'affiche `&lt;branche&gt;` dans la description | Claude Code échappe `<` et `>` dans la description | Écris `[branche]`, ou mets l'emplacement dans `argument-hint` |
| Les descriptions de certains skills semblent ignorées | Trop de skills : la liste dépasse son budget et les descriptions des moins utilisés sont retirées | `/doctor`, `/skill-doctor`, `skillOverrides` en `"name-only"` (chapitre 9) |
| Mon skill a remplacé un skill intégré (`/code-review`, `/debug`…) | Même nom qu'un skill intégré | Renomme ton skill |
| Un skill imbriqué (sous-dossier) n'apparaît pas | Il ne se charge que lorsque Claude touche un fichier de ce sous-dossier ; il ne se charge pas avec le sandbox actif | Demande à Claude d'ouvrir un fichier du sous-dossier, ou utilise `/add-dir` |
| Un skill avec `paths` ne s'active pas | Motifs relatifs au mauvais dossier | Écris les motifs relativement au dossier principal de la session (en général la racine du projet) |
| Mes skills personnels ont disparu | Déplacés dans la corbeille de Claude Code (cas connu des versions antérieures à v2.1.280) | Regarde dans `~/.claude/skills/.trash/` et remets le dossier en place avant qu'il soit nettoyé |
| Après modification, l'ancien comportement continue | Le skill déjà lancé n'est pas relu dans la conversation | Relance le skill, ou teste dans une nouvelle session |

## 10.2 Les commandes de diagnostic

| Commande | Pour |
|---|---|
| `/skills` | Voir les skills disponibles |
| `/reload-skills` | Forcer le rechargement |
| `/context` | Voir ce qui occupe le contexte |
| `/skill-doctor` | Coût et utilisation de chaque skill |
| `/doctor` | Diagnostic général |
| `claude --debug` | Voir les erreurs de lecture des en-têtes |
| `claude plugin validate .claude/skills` | Valider les en-têtes YAML (v2.1.233 ou plus récent) |
| `python3 outils/verifier-skill.py .claude/skills` | Vérifier tous les skills avec les règles de ce cours |

## 10.3 La démarche en cas de doute

1. **Le skill existe-t-il ?** `/skills`
2. **L'en-tête est-il lu ?** `python3 outils/verifier-skill.py` puis `claude plugin validate`
3. **Se lance-t-il manuellement ?** `/nom-du-skill`
4. **Se lance-t-il seul ?** Une phrase de test dans une nouvelle session
5. **Fait-il ce qui est demandé ?** Compare avec et sans skill (chapitre 8)

---
⬅️ [9. Notions avancées](09-avance.md) · 🏠 [Retour au sommaire](../README.md)
