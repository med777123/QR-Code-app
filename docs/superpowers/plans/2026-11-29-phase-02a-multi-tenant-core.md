# Phase 02-A implementation plan

1. Add failing Docker tests for the custom-user transition, domain constraints and cross-tenant API access.
2. Add the four Django domain apps and initial migrations, first applying `accounts` with transitional settings on the persistent Phase 01 database.
3. Implement tenant resolution, permission evaluation, tenant-filtered querysets and request middleware/DRF permissions.
4. Implement the minimal current-business/location API plus isolation helpers for files, exports and jobs.
5. Generate and validate migrations against PostgreSQL; verify migration replay on a fresh Docker test database.
6. Update the ERD, API conventions, architecture, security/RLS decision, progress, roadmap and test report.
7. Run Ruff, Django checks/migrations/tests and the existing frontend/integration suite exclusively through Docker.
8. Review the diff, commit, push `feature/02a-multi-tenant-core`, open a Pull Request to `main`, and wait for GitHub Actions without merging.
