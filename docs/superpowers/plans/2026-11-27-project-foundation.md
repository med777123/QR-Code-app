# ESIX Smart Business Project Foundation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Deliver a reproducible, same-origin Django/React foundation with PostgreSQL, optional Redis/Celery, locked dependencies, CI tooling, health endpoints, and proven Docker persistence.

**Architecture:** The repository root is the logical `ESIX-SMART-BUSINESS` environment. Nginx exposes one local origin, routes `/api/` and API documentation to Django, and routes all other requests to the Vite frontend. PostgreSQL is mandatory; Redis and Celery are enabled only through a Compose profile.

**Tech Stack:** Python 3.14, Django 6.0.x, Django REST Framework, drf-spectacular, React 19, TypeScript, Vite, Tailwind CSS 4, shadcn/ui, Motion, Lucide, PostgreSQL 18, Docker Compose, Ruff, pytest, ESLint, Vitest, Playwright.

**Spec:** `docs/PRD.md`, `docs/ARCHITECTURE.md`, `docs/SECURITY.md`, and the Phase 01 request dated 2026-11-27.

## Global Constraints

- No business feature, simulated integration, production deployment, secret, or paid service.
- All direct Python and npm dependencies are exact-pinned; lockfiles are committed.
- Development, testing, and production Django settings are separate.
- PostgreSQL is the only application database; readiness must prove a live database query and migrations.
- Local ports, containers, networks, and volumes use the `esix-smart-business` namespace and configurable host ports.
- TDD applies to health/readiness behavior and frontend/backend integration; generated scaffolding and declarative configuration are verified through builds and integration checks.

## Review Focus

- Database unavailable: `/api/v1/ready/` returns 503 while `/api/v1/health/` remains 200.
- Pending migrations: readiness returns 503 with a non-sensitive reason.
- Same-origin proxy: browser-facing `/api/v1/health/` works through Nginx without CORS.
- Optional services absent: the mandatory stack remains healthy without Redis or Celery.
- Restart: a marker written to PostgreSQL survives container restart/recreation using the named volume.

---

### Task 1: Repository foundation and dependency manifests

**Files:** Create the requested directory tree, root ignore/env/Compose files, backend requirement files, frontend package manifests, Dockerfiles, and dependency/license inventory.

**Interfaces:** Produces the paths, environment names, service names, ports, and exact package versions consumed by every later task.

- [ ] Create focused directories and exact-pinned dependency manifests.
- [ ] Install frontend packages to generate `package-lock.json`; initialize shadcn/ui using the Vite project configuration.
- [ ] Verify manifests with `npm ci`, `npm ls --depth=0`, and Python dependency installation during Docker build.
- [ ] Commit with `chore: scaffold project foundation`.

### Task 2: Django API foundation through TDD

**Files:** Create `backend/config/`, `backend/apps/core/`, `backend/tests/`, `backend/manage.py`, `backend/pytest.ini`, and settings modules.

**Interfaces:** Produces `GET /api/v1/health/`, `GET /api/v1/ready/`, `/api/v1/schema/`, `/api/v1/docs/`, and WSGI/ASGI entry points.

- [ ] Write API tests proving health, database readiness, pending-migration failure, JSON content type, and OpenAPI/Swagger availability.
- [ ] Run the tests and verify they fail because the routes do not exist.
- [ ] Implement minimal views, URL configuration, and split settings.
- [ ] Run backend tests and Ruff until green.
- [ ] Commit with `feat: add backend health and readiness API`.

### Task 3: React foundation and same-origin client through TDD

**Files:** Create the requested `frontend/src/` feature directories, app/client code, base shadcn component, locale files, Vitest setup, Playwright spec, ESLint and Vite configuration.

**Interfaces:** Consumes `/api/v1/health/`; produces a responsive foundation screen whose live status is loaded from the API through a relative URL.

- [ ] Write Vitest tests for loading, healthy, and unavailable states using the real client boundary.
- [ ] Run tests and verify expected failures before implementation.
- [ ] Implement the API client and accessible UI using shadcn/ui, Lucide, Tailwind semantic tokens, and reduced-motion-aware Motion.
- [ ] Run Vitest, ESLint, TypeScript, and production build until green.
- [ ] Commit with `feat: add frontend foundation shell`.

### Task 4: Containers, private networks, profiles, and reverse proxy

**Files:** Create `docker-compose.yml`, Dockerfiles, Nginx config, entrypoint/health scripts, infrastructure placeholders, and `.env.example`.

**Interfaces:** Consumes backend/frontend health endpoints; exposes Nginx at configurable `ESIX_HTTP_PORT` while keeping database and internal services off host interfaces by default.

- [ ] Configure mandatory `proxy`, `frontend`, `backend`, `postgres` services and optional `redis`, `celery_worker` services under profile `async`.
- [ ] Configure private frontend/backend networks, named persistent volumes, least-privilege containers, healthchecks, and dependency conditions.
- [ ] Build with `docker compose build` and start with `docker compose up -d --wait`.
- [ ] Verify container health, migrations, same-origin frontend/API/OpenAPI access, and absence of host database exposure.
- [ ] Commit with `chore: add isolated docker environment`.

### Task 5: Persistence, testing profile, and CI

**Files:** Create `docker-compose.test.yml`, `.github/workflows/ci.yml`, `scripts/verify-foundation.ps1`, and Playwright configuration.

**Interfaces:** Produces one repeatable verification command and CI jobs for backend, frontend, images, and E2E.

- [ ] Add an integration script that writes a unique PostgreSQL marker, restarts the database without deleting volumes, and asserts the marker persists.
- [ ] Run backend tests against PostgreSQL, frontend tests/build, and Playwright through the proxy.
- [ ] Validate optional Redis/Celery profile separately without making it mandatory.
- [ ] Commit with `ci: verify project foundation`.

### Task 6: Documentation and phase report

**Files:** Update `README.md`, `AGENTS.md`, `docs/API.md`, `docs/ARCHITECTURE.md`, `docs/DECISIONS.md`, `docs/PROGRESS.md`, `docs/TEST-REPORT.md`, and add dependency/license and local-operation documentation.

**Interfaces:** Records exact commands, observed results, limitations, decisions, and the next validation gate.

- [ ] Run the full verification suite fresh and record only observed results.
- [ ] Scan tracked files for secret-shaped values and review `git diff --check`.
- [ ] Update all phase documentation and prepare the final descriptive commit.
- [ ] Stop before merge, push, phase 2, Railway provisioning, or production deployment.
