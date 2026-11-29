# Phase 02-A — Multi-tenant core design

## Scope

This phase introduces the identity, business, membership, RBAC, subscription and audit foundations. It deliberately excludes login UX, billing-provider integration and business feature modules.

## Identity migration

`origin/main` already has Django's built-in auth migrations applied. The inspected persistent database contains no `auth_user` or `django_admin_log` rows. A direct `AUTH_USER_MODEL` switch would nevertheless make the migration graph inconsistent.

The safe sequence is therefore:

1. create `accounts.CustomUser` while the transitional settings still reference Django's built-in user;
2. apply only the accounts initial migration to existing Phase 01 databases;
3. activate `AUTH_USER_MODEL = "accounts.CustomUser"`;
4. apply the remaining domain migrations.

Fresh databases apply the final graph normally. The transition command refuses to run if legacy users or admin log rows exist, preventing silent data loss. Environments containing legacy identity data require a separately reviewed data migration.

## Domain boundaries

- `accounts`: `CustomUser` and identity invariants.
- `tenancy`: `Business`, `BusinessType`, `BusinessLocation`, `BusinessProfile`, `BusinessMembership`, `Invitation`, `Role`, `Permission`.
- `subscriptions`: `SubscriptionPlan`, `Subscription`, `SubscriptionHistory`.
- `audit`: append-only `AuditLog`.

Tenant-owned records carry a direct, non-null `business_id` whenever possible. UUID primary keys are opaque. Composite uniqueness and indexes start with `business_id`. Services validate that referenced roles, children and memberships belong to the same business.

## Tenant resolution and authorization

The client selects a public business slug. The server resolves it to an active membership and stores the validated UUID in the authenticated session. Subsequent requests use only this server-side session value. A request-provided `business_id` is never an authority source.

DRF views require authentication, an active tenant context and an explicit permission code. Object lookup always starts from a tenant-filtered queryset, returning a uniform 404 for foreign UUIDs. Service functions provide equivalent guards for jobs, exports and media paths.

## PostgreSQL RLS

Application filtering is mandatory in this phase. RLS is a complementary defence, but the Phase 01 application role is also the database owner and can bypass row policies. Enabling policies under that role would create a false assurance. This phase documents and tests the prerequisite role split; effective `FORCE ROW LEVEL SECURITY` is gated on a non-owner runtime role without `BYPASSRLS`.

## API surface

- `GET /api/v1/businesses/` lists only active memberships.
- `POST /api/v1/tenant-context/` selects a tenant by public slug after membership validation.
- `GET /api/v1/businesses/current/` returns the active business.
- `GET /api/v1/businesses/current/locations/` lists tenant locations.
- `GET /api/v1/businesses/current/locations/{uuid}/` resolves only inside the active tenant.

## Verification

Docker-only tests create two businesses and exercise membership denial, manual UUID substitution, foreign child lookup, permission denial, tenant-safe exports/media/job envelopes, model constraints and the identity transition guard.
