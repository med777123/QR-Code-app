# Phase 02 Identity, RBAC and Tenant Isolation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ajouter l'identité, les appartenances tenant, le RBAC backend, l'audit et une isolation PostgreSQL RLS démontrée, sans commencer les modules commerciaux.

**Architecture:** Conserver `django.contrib.auth.User` afin de ne pas casser les migrations déjà appliquées, et lui associer une identité email unique. Les ressources tenant portent un UUID `tenant_id`; le contexte tenant est résolu depuis une appartenance active, appliqué dans une transaction PostgreSQL et renforcé par RLS avec un rôle runtime non propriétaire et sans `BYPASSRLS`.

**Tech Stack:** Django 6, Django REST Framework, PostgreSQL 18 RLS, React/TypeScript, pytest, Vitest, Playwright, Docker Compose.

**Spec:** `docs/PRD.md`, `docs/ARCHITECTURE.md`, `docs/DATABASE-SCHEMA.md`, `docs/API.md`, `docs/SECURITY.md` et `AGENTS.md`.

## Global Constraints

- Aucun accès tenant ne dépend d'un filtre frontend ou d'un `tenant_id` client non validé.
- PostgreSQL reste l'unique stockage métier ; aucune donnée fictive en production.
- Le rôle applicatif runtime n'est ni superuser, ni propriétaire des tables, ni `BYPASSRLS`.
- Toute table tenant utilise `FORCE ROW LEVEL SECURITY` et refuse l'accès sans contexte.
- Authentification par session sécurisée et CSRF pour la console ; aucune API payante.
- Développement Docker, feature branch, Pull Request, CI et validation propriétaire avant fusion.

## Review Focus

- Un utilisateur membre de deux tenants ne doit jamais réutiliser le contexte du premier dans la requête suivante.
- Une tâche Celery sans contexte tenant doit échouer fermée, pas lire toutes les lignes.
- Un propriétaire de tenant ne doit pas obtenir un privilège plateforme ou super admin.
- Un identifiant tenant valide mais sans appartenance active doit produire une erreur uniforme sans fuite d'existence.
- Le rôle de migration ne doit jamais être utilisé par Gunicorn ou Celery.

---

### Task 1: Décision identité et schéma de tenancy

**Files:**
- Create: `backend/apps/accounts/`
- Create: `backend/apps/tenancy/`
- Create: `backend/tests/accounts/test_identity_models.py`
- Create: `backend/tests/tenancy/test_tenant_models.py`
- Modify: `backend/config/settings/base.py`
- Modify: `docs/DECISIONS.md`
- Modify: `docs/DATABASE-SCHEMA.md`

**Interfaces:**
- Produces: `AccountIdentity`, `Tenant`, `Membership`, `MembershipRole`
- Consumes: `django.contrib.auth.User`

- [ ] Écrire les tests modèles : email normalisé unique, UUID tenant, slug insensible à la casse, unicité `(tenant, user)`, statut actif et rôles bornés.
- [ ] Exécuter les tests et observer l'échec faute de modèles.
- [ ] Implémenter les modèles et migrations sans changer `AUTH_USER_MODEL`.
- [ ] Exécuter migrations sur base vide et copie de la base de développement, puis les tests.
- [ ] Documenter la décision de conserver l'utilisateur Django et les conséquences.

### Task 2: Séparation des rôles PostgreSQL

**Files:**
- Create: `infrastructure/docker/postgres/`
- Create: `scripts/bootstrap-database-roles.ps1`
- Modify: `docker-compose.yml`
- Modify: `.env.example`
- Modify: `backend/config/settings/base.py`
- Create: `backend/tests/tenancy/test_database_roles.py`

**Interfaces:**
- Produces: rôle migrateur propriétaire et rôle runtime limité
- Consumes: variables PostgreSQL séparées

- [ ] Écrire un test d'intégration vérifiant `rolsuper=false`, `rolbypassrls=false` et absence de propriété des tables pour le rôle runtime.
- [ ] Observer l'échec avec l'utilisateur unique actuel.
- [ ] Ajouter un bootstrap idempotent et séparer les connexions migration/runtime dans les entrypoints.
- [ ] Vérifier que Gunicorn et Celery utilisent uniquement le rôle runtime.
- [ ] Prouver les migrations et la readiness avec les rôles séparés.

### Task 3: Contexte tenant transactionnel et RLS

**Files:**
- Create: `backend/apps/tenancy/context.py`
- Create: `backend/apps/tenancy/middleware.py`
- Create: `backend/apps/tenancy/migrations/`
- Create: `backend/tests/tenancy/test_rls_isolation.py`

**Interfaces:**
- Produces: `tenant_scope(tenant_id: UUID)`, contexte transactionnel et politiques RLS
- Consumes: appartenance active et rôle runtime de Task 2

- [ ] Écrire les tests d'isolation : tenant A/B, absence de contexte, contexte invalide, écriture croisée et réutilisation de connexion.
- [ ] Observer les lectures croisées avant RLS.
- [ ] Implémenter `SET LOCAL app.current_tenant_id`, politiques `USING`/`WITH CHECK` et `FORCE ROW LEVEL SECURITY`.
- [ ] Vérifier le refus fermé sur API, ORM direct et nouvelle transaction.

### Task 4: Matrice RBAC backend

**Files:**
- Create: `backend/apps/tenancy/permissions.py`
- Create: `backend/apps/tenancy/services.py`
- Create: `backend/tests/tenancy/test_rbac_matrix.py`
- Modify: `docs/SECURITY.md`
- Modify: `docs/API.md`

**Interfaces:**
- Produces: `has_tenant_permission(user, tenant, action) -> bool` et permission DRF
- Consumes: `MembershipRole`

- [ ] Écrire la matrice de tests owner/admin/manager/editor/analyst/viewer pour chaque action Phase 02.
- [ ] Observer les refus/permissions manquants.
- [ ] Implémenter une table de permissions explicite côté backend et une classe DRF sans confiance dans le frontend.
- [ ] Tester utilisateur inactif, membership suspendue et tenant désactivé.

### Task 5: Authentification session et parcours frontend

**Files:**
- Create: `backend/apps/accounts/api/`
- Create: `frontend/src/features/auth/`
- Create: `frontend/src/features/tenant-switcher/`
- Create: `backend/tests/accounts/test_auth_api.py`
- Create: `frontend/src/features/auth/auth.test.tsx`
- Modify: `frontend/src/services/api.ts`

**Interfaces:**
- Produces: login/logout/session courante et sélection de tenant validée
- Consumes: identité email, memberships et RBAC

- [ ] Écrire les tests CSRF, session, identifiants invalides, désactivation et changement de tenant.
- [ ] Implémenter les endpoints versionnés et erreurs uniformes.
- [ ] Implémenter les écrans accessibles FR/EN/AR RTL sans bouton décoratif.
- [ ] Vérifier session `HttpOnly`, `SameSite`, rotation et absence de secret dans le stockage navigateur.

### Task 6: Audit et super administration minimale

**Files:**
- Create: `backend/apps/audit/`
- Create: `backend/apps/platform_admin/`
- Create: `backend/tests/audit/test_audit_log.py`
- Create: `backend/tests/platform_admin/test_platform_permissions.py`

**Interfaces:**
- Produces: événements d'audit append-only et opérations plateforme séparées
- Consumes: acteur, tenant, action, cible, justification et métadonnées filtrées

- [ ] Écrire les tests d'immutabilité, absence de secrets, justification obligatoire et séparation plateforme/tenant.
- [ ] Implémenter l'écriture d'audit transactionnelle et les permissions super admin explicites.
- [ ] Tester qu'un owner tenant ne peut jamais accéder aux opérations plateforme.

### Task 7: Workers, exports et fichiers sous contexte tenant

**Files:**
- Create: `backend/apps/tenancy/tasks.py`
- Create: `backend/tests/tenancy/test_async_isolation.py`
- Modify: `backend/config/celery.py`

**Interfaces:**
- Produces: enveloppe de tâche tenant validée et refus sans contexte
- Consumes: `tenant_scope` et identité de l'acteur

- [ ] Écrire les tests de tâche sans tenant, tenant supprimé, appartenance révoquée et retry.
- [ ] Implémenter une enveloppe sérialisant uniquement des UUID validés, jamais un objet utilisateur complet.
- [ ] Vérifier idempotence et isolation sur deux tenants concurrents.

### Task 8: Validation Phase 02 et documentation

**Files:**
- Modify: `docs/ARCHITECTURE.md`
- Modify: `docs/SECURITY.md`
- Modify: `docs/API.md`
- Modify: `docs/DATABASE-SCHEMA.md`
- Modify: `docs/TEST-REPORT.md`
- Modify: `docs/PROGRESS.md`

**Interfaces:**
- Produces: rapport Phase 02 et preuve de porte
- Consumes: toutes les suites précédentes

- [ ] Exécuter Ruff, pytest complet, vérifications migrations, ESLint, TypeScript, Vitest, build et Playwright dans Docker.
- [ ] Exécuter la matrice d'isolation avec deux tenants, deux utilisateurs, un worker et le rôle runtime réel.
- [ ] Scanner secrets, dépendances et images avec les outils gratuits approuvés au moment de la phase.
- [ ] Pousser la feature branch, créer la Pull Request et attendre tous les jobs CI.
- [ ] Rapporter PASS/FAIL/PARTIAL/BLOCKED et attendre la validation avant Phase 03.
