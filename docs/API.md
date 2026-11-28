# Contrat API initial

État : contrat initial ; les endpoints de plateforme ci-dessous sont implémentés, les surfaces métier restent spécifiées uniquement.

| Endpoint implémenté | Rôle | Dépendance vérifiée |
| --- | --- | --- |
| `GET /api/v1/health/` | Liveness du processus API | Aucune dépendance externe |
| `GET /api/v1/ready/` | Disponibilité réelle | Connexion PostgreSQL et absence de migration en attente |
| `GET /api/v1/schema/` | Contrat OpenAPI 3 | drf-spectacular |
| `GET /api/v1/docs/` | Swagger UI | Schéma OpenAPI |

Base `/api/v1/`, JSON UTF-8, schéma OpenAPI versionné. Authentification par session sécurisée pour la console et protection CSRF ; actions machine/webhook par secret/signature spécifiques. Le tenant est choisi parmi les appartenances de l'utilisateur et résolu côté serveur. Pagination cursor, tri et filtres en liste blanche ; erreur uniforme avec `code`, `message`, `field_errors`, `request_id`.

| Famille | Opérations prévues |
| --- | --- |
| `/auth`, `/me`, `/memberships` | inscription, connexion, récupération, invitation, profil et tenant actif |
| `/admin/tenants`, `/admin/plans` | opérations super admin avec RBAC et audit |
| `/tenants/{id}/business` | profil, sites, médias et configuration |
| `/tenants/{id}/catalog` | catégories, objets, publication, import OCR et candidats |
| `/tenants/{id}/designs`, `/templates` | projets, révisions, prévisualisation et publication |
| `/tenants/{id}/qrs` | création, destination, export et statistiques |
| `/tenants/{id}/reviews` | modération et réponses |
| `/tenants/{id}/campaigns`, `/analytics` | campagnes et rapports agrégés |
| `/tenants/{id}/subscription`, `/billing` | plan, factures et état de paiement |
| `/tenants/{id}/notifications`, `/audit` | notifications et journal selon permission |
| `/public/sites/{slug}`, `/r/{token}`, `/public/reviews` | lecture publiée, redirection contrôlée, dépôt d'avis protégé |
| `/webhooks/payments/{provider}` | réception signée, dédupliquée et rejouable |

Toutes les écritures sensibles exigent permission, validation, quota et journalisation adaptés. `Idempotency-Key` pour paiements, imports et création de ressources à risque de duplication. Aucun fichier n'est servi par une URL d'objet durable publique sans décision de publication. Les contrats précis (champs, codes, exemples, schémas) seront écrits au rythme de chaque domaine avant son implémentation et testés contre OpenAPI.
