# Exemple : module notifications

**En une phrase :** quand un événement important se produit (inscription, paiement), le module enregistre une notification et l'envoie par email ; l'utilisateur la retrouve ensuite dans son tableau de bord.

**Fichiers**
- `NotificationController` : les routes de l'utilisateur (`/api/notifications`) pour lister ses notifications et les marquer comme lues.
- `NotificationService` : crée les notifications, choisit le modèle d'email et déclenche l'envoi.
- `Notification` : la table des notifications (destinataire, type, message, lue ou non).
- `NotificationRepository` : lit et enregistre les notifications.
- `EmailTemplates` : les textes des emails, un par type d'événement.

**Parcours d'une notification**
1. Un autre module appelle `NotificationService.notifier(utilisateur, type)`.
2. Le service enregistre la notification, puis envoie l'email correspondant.
3. L'utilisateur ouvre son tableau de bord : `GET /api/notifications` renvoie ses notifications non lues.

**Résumé**
Un événement crée une notification.
Elle est enregistrée, puis envoyée par email.
L'utilisateur la consulte dans son tableau de bord.
