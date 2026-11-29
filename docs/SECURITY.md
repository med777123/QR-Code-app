# Modèle de sécurité

État : exigences et plan de contrôle ; les contrôles de fondation ci-dessous sont implémentés, les contrôles métier et multi-tenant restent à réaliser.

## Contrôles de fondation implémentés

- Conteneurs applicatifs non-root, images et dépendances directes verrouillées, hashes Python et lock npm.
- PostgreSQL et Redis sans port hôte ; réseau de données Docker interne ; accès navigateur uniquement via le proxy same-origin.
- Secrets injectés par variables d'environnement, `.env` ignoré, valeurs de production obligatoires dans l'override Compose.
- Réglages production Django : HTTPS derrière proxy, redirection SSL, cookies sécurisés, HSTS, protection MIME et `DEBUG=False`.
- GitHub Actions à permissions minimales et actions tierces épinglées par SHA ; aucun job de déploiement.

Ces mesures ne constituent pas encore un audit de sécurité. RLS, RBAC, CSP, rate limiting, scans automatisés, gestion des uploads et tests OWASP appartiennent aux phases ultérieures.

## Actifs et menaces

Actifs : identités, données commerciales, avis, PDFs importés, médias, données de paiement limitées aux références fournisseur, journaux et secrets. Menaces prioritaires : lecture inter-tenant, escalade de rôle, URLs de QR malveillantes, SSRF via import et aperçu, PDF hostile, XSS dans contenu publié, usurpation de webhook, abus d'avis, fuite de secrets et restauration impossible.

## Contrôles obligatoires

- Auth : sessions `HttpOnly`, `Secure`, `SameSite`, rotation, CSRF, limitation de tentatives, récupération à jeton court et usage unique ; MFA pour super admin avant production.
- RBAC : permissions par action/ressource côté backend ; propriétaire, gestionnaire, éditeur, analyste, lecteur selon matrice à finaliser ; support et super admin séparés avec accès justifié et audité.
- Tenants : RLS PostgreSQL + filtrage applicatif, refus sans contexte, rôle DB sans bypass, tests inter-tenant sur API, workers, exports et objets.
- Entrées : validation stricte, échappement HTML, CSP, limites de taille/type, analyse des fichiers, traitement OCR isolé avec ressources plafonnées ; aucune URL arbitraire récupérée par le serveur sans garde SSRF.
- QR : schémas HTTPS autorisés pour redirections web, destinations contrôlées et réévaluées, domaine de résolution dédié, limites de débit et consentement pour analytics.
- Paiement : collecte de cartes hébergée chez le fournisseur ; ne stocker ni PAN ni secret de paiement ; vérifier signature et horodatage de webhook, dédupliquer les événements.
- Secrets : variables chiffrées côté plateforme, aucun secret dans Git, rotation, permissions minimales. Logs structurés sans payload sensible ; journal d'audit append-only et conservation définie.
- Chaîne d'approvisionnement : lockfiles, scans de dépendances et images, licences vérifiées, revue des mises à jour et provenance des builds.
- Continuité : sauvegarde DB et objets, chiffrement, test de restauration, RPO/RTO mesurés, procédure d'incident et de notification.

## Preuves exigées avant production

Tests d'autorisation et RLS, tests d'upload hostile, XSS, CSRF, webhook rejoué, QR abusif, revue OWASP, scan de dépendances, restauration sur staging isolé et revue manuelle des permissions. Une conformité légale ou sécurité ne sera pas affirmée sans audit correspondant.

## Contrôles Phase 02-A

- `CustomUser` UUID avec email unique; transition de migration refusée si des identités historiques sont détectées.
- Email normalisé en minuscules avec contrainte fonctionnelle `LOWER(email)`; migration réelle de la FK Django Admin integer/bigint vers UUID testée.
- Résolution tenant exclusivement par appartenance active; sélection persistée dans la session serveur.
- Permissions RBAC vérifiées dans DRF; lookups enfants filtrés avant résolution de l'UUID, empêchant l'IDOR inter-tenant.
- Helpers tenant obligatoires pour chemins médias, exports et enveloppes de jobs.
- Relations rôle/membership/invitation et historique d'abonnement validées contre les associations cross-tenant.
- L'auteur d'une invitation doit avoir une appartenance active au tenant, contrôlée par modèle et trigger PostgreSQL.
- Les managers `objects` tenant refusent les accès non scopés; l'accès global porte le nom explicite `all_objects` et n'est utilisé que dans les chemins internes avec filtres/contrôles.
- Journal d'audit append-only renforcé par trigger PostgreSQL.
- Tests Docker avec deux entreprises couvrant slug étranger, UUID enfant modifié, session falsifiée, permission absente, export et job étrangers.

Limite ouverte : RLS n'est pas réellement protecteur tant que `esix_app` reste superuser/propriétaire/BYPASSRLS. Cette limite est mesurée et non masquée; voir [RLS-EVALUATION.md](RLS-EVALUATION.md).
