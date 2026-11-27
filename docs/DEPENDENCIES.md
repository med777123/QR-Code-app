# Dependency and license inventory

Recorded on 2026-11-27 from the npm registry and PyPI project metadata. Exact direct versions appear in `package.json` and `backend/requirements/*.in`; transitive npm versions are locked by `package-lock.json`. The Python resolved lock is generated from the approved inputs before containers are built.

| Dependency | Version | License |
| --- | ---: | --- |
| Django | 6.0.10 | BSD-3-Clause |
| Django REST Framework | 3.18.3 | BSD-3-Clause |
| drf-spectacular | 0.30.0 | BSD-3-Clause |
| psycopg | 3.3.9 | LGPL-3.0-only |
| Celery | 5.7.0 | BSD-3-Clause |
| redis-py | 8.2.0 | MIT |
| Gunicorn | 27.0.1 | MIT |
| pytest | 9.2.0 | MIT |
| pytest-django | 4.14.0 | BSD-3-Clause |
| pytest-cov | 7.1.0 | MIT |
| Ruff | 0.17.6 | MIT |
| React / React DOM | 19.3.1 | MIT |
| Vite | 8.4.0 | MIT |
| TypeScript | 6.0.3 | Apache-2.0 |
| Tailwind CSS / Vite plugin | 4.3.5 | MIT |
| shadcn CLI | 4.23.1 | MIT |
| Motion | 14.14.0 | MIT |
| Lucide React | 1.82.0 | ISC |
| ESLint | 10.16.0 | MIT |
| Vitest | 5.1.2 | MIT |
| Playwright Test | 1.65.1 | Apache-2.0 |

Container image versions and immutable digests are recorded after the first successful build. Any new dependency requires a version, license, maintenance review, and lockfile update.
