---
name: nom-du-skill
description: À_REMPLACER — ce que fait le skill. À utiliser quand [situations, avec les mots que tu tapes vraiment]. Pas pour [ce qui n'est pas concerné].
argument-hint: [ce qu'il faut taper après la commande]
---

<!-- Deux façons de recevoir des informations au moment de l'appel :
     1. $ARGUMENTS : tout le texte tapé après la commande. Le plus simple.
     2. Arguments nommés : ajoute dans l'en-tête la ligne « arguments: [source, cible] »,
        puis écris $source et $cible dans le corps. Pour /nom-du-skill dev main,
        $source vaut dev et $cible vaut main.
     $ARGUMENTS s'écrit TEL QUEL : c'est l'emplacement, pas la valeur.
     Supprime ces commentaires avant usage. -->

Cible : $ARGUMENTS

À_REMPLACER — ce que Claude doit produire pour cette cible.

1. Si la cible est vide ou ambiguë, demande-la avant de continuer.
2. À_REMPLACER — étape suivante.
3. Termine par À_REMPLACER (format de la réponse).
