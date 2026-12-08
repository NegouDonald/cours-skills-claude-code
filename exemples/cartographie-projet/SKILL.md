---
name: cartographie-projet
description: Explore un dépôt et rend une carte du projet — technologies, structure, commandes de build et de test, conventions, points sensibles — avec un brouillon de CLAUDE.md. À lancer avec /cartographie-projet au début du travail sur un projet.
disable-model-invocation: true
context: fork
agent: Explore
background: false
---

Explore ce dépôt sans rien modifier, puis rends une carte du projet.

1. Technologies et versions : langages, frameworks, base de données, d'après les fichiers de configuration.
2. Structure : les dossiers principaux et leur rôle, une ligne chacun.
3. Commandes réellement disponibles pour installer, lancer, compiler, tester et vérifier le style, avec le fichier où tu les as trouvées.
4. Conventions observées dans le code : organisation en couches, nommage, gestion des erreurs, style des tests, test à prendre pour modèle.
5. Points sensibles : fichiers de secrets à ne jamais lire (`.env*`, clés), déploiement automatique, migrations de base de données, code mort.

Pour chaque information, indique le fichier source. Si une information ne peut pas être confirmée, écris « non confirmé » au lieu de supposer.
N'ouvre aucun fichier de secrets. Ne modifie aucun fichier.

Termine par un brouillon de CLAUDE.md de moins de 80 lignes, avec les sections : règles impératives, structure, commandes, avant d'annoncer « terminé », conventions, situations connues.
