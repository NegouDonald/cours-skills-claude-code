# CLAUDE.md — [Nom du projet]

<!-- Modèle de CLAUDE.md, à placer à la racine du projet.
     - Moins de 200 lignes : ce fichier est chargé dans CHAQUE session.
     - Seulement ce qui est vrai tout le temps. Les procédures vont dans des skills,
       les conventions d'une partie du code dans .claude/rules/ avec paths:.
     - Les skills du dépôt de cours lisent ici les commandes du projet : remplis bien la section « Commandes ».
     - Pour démarrer vite : lance le skill /cartographie-projet, puis corrige son brouillon.
     Supprime ces commentaires et les crochets. -->

[Une phrase : ce qu'est le projet et à quoi il sert.]

## Règles impératives

1. [Ce qui ne doit jamais arriver, avec la raison. Exemple : un push sur `main` déploie en production, donc ne jamais committer ni pousser sans demande explicite.]
2. Secrets : ne jamais lire, afficher ni committer les fichiers `.env*`. Ne jamais écrire de mot de passe, de jeton ou de clé dans les logs.
3. [Opérations interdites : base de production, serveur…]
4. [Langue de l'interface, des messages d'erreur, des commentaires et des commits.]

> Ces règles sont des consignes. Les interdictions importantes doivent AUSSI être des règles de permissions dans `.claude/settings.json`.

## Structure

```
[dossier/]          [rôle en une ligne]
[dossier/]          [rôle en une ligne]
```

## Commandes

- Installer : `[commande]`
- Lancer en local : `[commande]` (port [N])
- Compiler : `[commande]`
- Tester : `[commande]`
- Vérifier le style : `[commande]`

## Avant d'annoncer « terminé »

- [Commandes de vérification à lancer selon ce qui a changé]
- Dire clairement ce qui n'a pas pu être testé.

## Conventions

- [Organisation du code : couches, un dossier par fonctionnalité…]
- [Nommage, gestion des erreurs, journalisation]
- [Style des tests : framework, emplacement, test à prendre pour modèle]

## Situations connues (ne pas « corriger » sans demande)

- [Particularités volontaires, dettes connues, code mort à ne pas imiter]

## Documentation à tenir à jour

- [Quel fichier mettre à jour après quel type de changement]

## Commits

[Format des messages, par exemple : `type(portée): description`.]
