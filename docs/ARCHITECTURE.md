# Architecture cible

État : architecture cible ; le socle d'exécution de la Phase 01 est implémenté localement.

## Socle Phase 01 livré

Le monorepo sépare Django/DRF, React/Vite, l'infrastructure et les tests. Nginx est l'unique port hôte (`8088` par défaut) et route le frontend et `/api/` sur la même origine. PostgreSQL, le backend, le frontend et le proxy disposent de healthchecks. Le réseau `data` est interne ; seuls le proxy, le frontend et le backend partagent le réseau `edge`. Les volumes nommés conservent PostgreSQL, Redis et les fichiers statiques.

Redis et Celery sont disponibles uniquement avec le profil Compose `async`. Le développement utilise Vite, les tests ont un override isolé, et la cible frontend de production compile les assets puis les sert avec Nginx. Les réglages Django sont séparés en `development`, `testing` et `production`. Railway reste une cible documentaire sans ressource créée.

## Topologie vérifiée en Phase 01-B

Le rendu Compose et les conteneurs actifs confirment deux réseaux dédiés : `esix-smart-business_data`, interne, relie PostgreSQL, backend, Redis et Celery ; `esix-smart-business_edge` relie proxy, frontend et backend. Seul le proxy publie un port hôte (`8088:8080`). PostgreSQL, Redis, backend, frontend et Celery n'exposent aucun port hôte. Aucun service ne monte `/var/run/docker.sock` et aucun n'utilise le mode privilégié.

Les volumes `esix_postgres_data`, `esix_redis_data` et `esix_static_data` sont préfixés par le projet Compose et distincts des autres applications. Les tests Compose utilisent un nom de projet séparé ; leurs conteneurs, réseaux et volumes temporaires sont contrôlés puis retirés sans `down -v` ni prune. L'override de test monte uniquement le workflow CI en lecture seule pour son test de régression. Voir [ENVIRONMENT-ISOLATION.md](ENVIRONMENT-ISOLATION.md).

Le backend et Celery s'exécutent sous l'utilisateur `esix`, et le frontend sous `node`. Les images officielles PostgreSQL et Redis lancent leur processus principal sous leurs UID dédiés après l'entrypoint. Nginx conserve un master root avec des workers `nginx`; les root filesystems ne sont pas encore en lecture seule. Ce résidu est documenté comme durcissement ultérieur, pas comme propriété déjà corrigée.

```mermaid
flowchart LR
  V[Visiteurs et équipes] --> W[React + Vite : landing, console et site public]
  W --> A[Django + DRF : API et administration]
  A --> P[(PostgreSQL : données métier, RLS)]
  A --> O[Stockage d'objets durable : PDF et médias]
  A --> Q[File de tâches durable en PostgreSQL]
  Q --> K[Worker Django : OCR, exports, notifications]
  K --> P
  K --> O
  A --> E[Email et paiement : adaptateurs configurés]
```

## Découpage

- Monorepo proposé : `backend/` (Django, DRF, apps par domaine), `frontend/` (React/TypeScript/Vite), `infra/` (Docker, Compose, Railway), `docs/`. Les frontières de domaine sont accounts, tenancy, subscriptions, business, catalog, publishing, qr, reviews, marketing, analytics, billing, notifications, audit.
- Frontend : routes publiques et console, composants shadcn/ui adaptés au design system, Tailwind, Motion avec respect de `prefers-reduced-motion`, traductions et direction RTL. Aucune autorisation ne dépend du seul frontend.
- Backend : API `/api/v1`, service de domaine par cas d'usage, transactions atomiques, validation explicite ; endpoints publics séparés, lecture limitée aux contenus publiés. Django admin réservé aux opérateurs et non exposé comme console métier.
- Traitements longs : tâche enregistrée en PostgreSQL, worker séparé, reprise/idempotence, limites de taille et temps ; résultat attaché au tenant. Le choix d'une bibliothèque de file est reporté à la phase d'implémentation après vérification de maintenance/licence.
- Stockage : PostgreSQL pour identités, contenus, événements, facturation, audits, état des jobs et métadonnées. Stockage d'objets pour binaires avec clés opaques, URL courtes signées et analyse de fichiers. Une sauvegarde couvre les deux systèmes.

## Isolation multi-tenant

Schéma PostgreSQL partagé avec `tenant_id` sur chaque table métier. Chaque requête authentifiée résout une appartenance active ; la sélection du tenant vient d'un identifiant serveur validé, jamais d'un `tenant_id` fourni librement par le client. Les opérations DB se font dans une transaction avec contexte tenant fixé localement. Des politiques PostgreSQL RLS en refus par défaut couvrent lecture et écriture ; rôle applicatif sans `BYPASSRLS`, distinct du propriétaire des tables, et `FORCE ROW LEVEL SECURITY` sur les tables tenant. Une couche de managers/services Django applique également le filtrage. Les jobs, exports et accès aux objets recréent ce contexte. Les opérations super admin ont des chemins et droits dédiés, avec justification et audit ; aucun « mode admin » implicite sur les requêtes client.

La documentation PostgreSQL précise que le propriétaire peut contourner RLS sans `FORCE` et qu'une table sans politique active refuse par défaut les lignes : [Row Security Policies](https://www.postgresql.org/docs/17/ddl-rowsecurity.html). Les contraintes référentielles peuvent produire des canaux indirects ; les identifiants publics doivent donc être opaques et les erreurs uniformisées.

## Publication et QR

Un site public est sélectionné par hôte vérifié ou route publiée, jamais par en-tête non approuvé. Les QR dynamiques pointent vers une URL stable sous un domaine contrôlé et sont résolus vers une destination validée, avec anti-redirection abusive et code HTTP adapté. Un QR Wi-Fi contient uniquement un payload Wi-Fi local : son scan ne peut être mesuré par le serveur. Un QR Google Review pointe vers l'URL d'avis configurée et validée ; sa destination externe n'est pas contrôlée après redirection.

## Déploiement et opérations

Compose pour développement et tests avec PostgreSQL ; Railway ciblé pour frontend, API, worker et PostgreSQL, secrets par environnement. Staging séparé, migrations compatibles avec la version précédente, contrôles de santé, logs structurés sans données sensibles, métriques et alertes. Déploiement de production seulement après approbation. Voir [RAILWAY-DEPLOYMENT.md](RAILWAY-DEPLOYMENT.md).
