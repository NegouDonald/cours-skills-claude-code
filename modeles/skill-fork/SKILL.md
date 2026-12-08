---
name: nom-du-skill
description: À_REMPLACER — une tâche d'exploration ou d'analyse qui lit beaucoup de fichiers. À lancer avec /nom-du-skill.
disable-model-invocation: true
context: fork
agent: Explore
background: false
argument-hint: [cible facultative]
---

<!-- Modèle pour un skill exécuté dans un subagent (context: fork).
     - Le subagent ne voit pas ta conversation : la consigne doit se suffire à elle-même.
     - Il faut une tâche explicite : des consignes générales ne produisent rien.
     - agent: Explore lit et cherche sans modifier.
     - background: false → ta conversation attend le résultat.
     Supprime ces commentaires avant usage. -->

À_REMPLACER — la tâche, en une phrase. Ne modifie aucun fichier.

Cible (facultative) : $ARGUMENTS

1. À_REMPLACER — ce qu'il faut chercher.
2. À_REMPLACER — ce qu'il faut analyser.
3. Pour chaque information, indique le fichier source. Si une information ne peut pas être confirmée, écris « non confirmé ».

Rends un résultat de moins de 60 lignes, au format suivant :
- À_REMPLACER
