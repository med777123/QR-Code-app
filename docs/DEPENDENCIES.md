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
| packaging | 26.4 | Apache-2.0 or BSD-2-Clause |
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

## Images officielles vérifiées

| Image | Tag | Digest observé lors de la construction |
| --- | --- | --- |
| Python | `3.14.0-slim-bookworm` | `sha256:d13fa0424035d290decef3d575cea23d1b7d5952cdf429df8f5542c71e961576` |
| Node.js | `22.23.0-alpine` | `sha256:ab07539e0988b63558ff621f5fbe1077054c39d9809112974fb79993949d41cd` |
| PostgreSQL | `18.6-alpine` | `sha256:9ba53c7d41ea093baf5c1ba635ba5434c4f979880527d49bb7d9237d3193085b` |
| Nginx | `1.28.0-alpine` | `sha256:30f1c0d78e0ad60901648be663a710bdadf19e4c10ac6782c235200619158284` |
| Redis | `8.2.0-alpine` | `sha256:7521abdff715d396aa482183942f3fe643344287c29ccb66eee16ac08a92190f` |
| Playwright | `v1.65.1-noble` | `sha256:1507cbfc550a63a6b7396791ca4f00df17beb56342d2447b3f106c306f525579` |

Les tags exacts sont utilisés dans les fichiers ; les digests servent de trace de provenance Phase 01. Toute nouvelle dépendance exige une revue de version, licence et maintenance, puis une mise à jour du lock.
