# Pièges connus du projet

Format : symptôme → cause fréquente → où regarder.

Ce fichier contient ce que Claude ne peut pas deviner en lisant le code : les bugs déjà rencontrés dans ce projet et leurs causes.
- Ajoute une ligne après chaque bug qui pourrait revenir.
- Retire une ligne quand un test de non-régression protège désormais contre ce bug.
- Pour démarrer, demande à Claude de lister les bugs déjà corrigés à partir de l'historique Git (`git log --grep="^fix"`), puis garde ceux qui aident à diagnostiquer.

## Exemples à remplacer par les pièges de ton projet

- Colonne ou table manquante en production alors que tout marche en local → le schéma local est créé automatiquement, celui de la production ne l'est pas → fichiers de migration.
- Erreur 401 juste après un changement de mot de passe → les jetons émis avant le changement sont révoqués → filtre d'authentification.
- Message d'erreur absent dans l'interface → l'API renvoie l'erreur sous une autre clé que celle lue par le frontend → gestionnaire d'erreurs du contrôleur concerné.
