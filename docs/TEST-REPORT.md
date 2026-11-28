# Rapport de vérification

Date : 27 novembre 2026 · Phase 0 documentaire.

## Vérifications réellement effectuées

| Contrôle | Résultat | Preuve / limite |
| --- | --- | --- |
| Inventaire du dossier initial | PASS | Dossier vide ; `rg --files` sans résultat ; `git status` indique l'absence de dépôt Git. |
| Recherche documentaire officielle | PASS | Compatibilité Django/DRF, comportement RLS PostgreSQL, licence Tesseract, sauvegardes et tarifs Railway consultés et reliés dans les documents. |
| Présence des documents demandés | PASS | Contrôle PowerShell exécuté : `required=15 missing=0`, dont `AGENTS.md`, `README.md` et les 13 documents dans `docs/`. |
| Liens Markdown internes | PASS | Contrôle des liens `.md` exécuté : `broken_internal_links=0`. |
| Publication Git | PASS | Dépôt initialisé sur `main`, commit documentaire créé et branche poussée vers `origin/main` avec suivi distant configuré. |
| Exécution de tests applicatifs | NON APPLICABLE | Aucun code applicatif ni configuration de tests en phase 0. Aucun test applicatif n'est déclaré réussi. |
| Validation des exigences par le propriétaire | PENDING | Documents proposés ; approbation de la phase 0 attendue. |

## Limites et contrôles à venir

Les objectifs de performance, d'accessibilité, de sécurité, de reprise et d'isolation ne sont pas mesurés. Les scénarios d'essai correspondants seront implémentés et exécutés dans les phases indiquées par `ROADMAP.md`. Les versions/licences des dépendances n'ont pas été verrouillées car rien n'a été installé.

**Statut de phase : PARTIAL** — conception et publication Git réalisées ; validation du propriétaire encore attendue.

---

## Phase 01 — Project Foundation

Dates d'exécution : 27–28 novembre 2026. Environnement : Windows, Docker Engine 28.4.0, Docker Compose 2.39.4, Python 3.14.0, Node.js 22.23.x.

| Contrôle exécuté | Résultat réel | Statut |
| --- | --- | --- |
| `pytest backend/tests -q` | `7 passed in 0.35s` après ajout du test de régression CI | PASS |
| `ruff check backend` | `All checks passed!` | PASS |
| `ruff format --check backend` | `18 files already formatted` | PASS |
| `pip check` | `No broken requirements found.` | PASS |
| Django production `check --deploy --fail-level WARNING` | `System check identified no issues` avec variables temporaires non sensibles | PASS |
| `npm ci` | 425 paquets installés, audit npm : `0 vulnerabilities` | PASS |
| ESLint + TypeScript | aucun avertissement ESLint ; `tsc -b` réussi | PASS |
| Vitest | `3 passed` dans 1 fichier | PASS |
| Build Vite | build réussi ; bundle principal 403.34 kB, gzip 132.49 kB | PASS |
| Build frontend production | cible multi-stage Node/Nginx construite ; bundle principal 403.34 kB, gzip 132.49 kB | PASS |
| `docker compose build` | backend et frontend construits | PASS |
| Services indispensables | PostgreSQL, backend, frontend et proxy : `healthy` | PASS |
| Profil `async` | Redis et Celery : `healthy` après ajout explicite de `packaging==26.4` | PASS |
| Migrations Django | 18 migrations présentes ; `migrate --check` réussi | PASS |
| HTTP same-origin | frontend 200, health `ok`, ready `ready`, OpenAPI 200 | PASS |
| Persistance PostgreSQL | marqueur UUID technique inséré, relu après redémarrage PostgreSQL, puis table de sonde supprimée | PASS |
| Playwright Chromium | `2 passed` : UI + API same-origin, readiness, schéma et Swagger | PASS |
| Compose testing isolé | backend `6 passed`, frontend `3 passed`; ressources de test supprimées ensuite | PASS |
| Compose development/testing/production | les trois configurations passent `docker compose config`; production exige les secrets | PASS |

### Défauts rencontrés et corrigés

- Permissions Vite insuffisantes sur `/app` puis `node_modules/.vite` : installation npm déplacée sous l'utilisateur non-root `node`.
- Celery ne démarrait pas avec Redis car Kombu importait `packaging` : dépendance directe verrouillée avec hashes, puis worker retesté healthy.
- Résolution de `@playwright/test` depuis `tests/e2e` : lanceur Node portable ajouté, sans déplacer les tests hors de la structure demandée.
- Gunicorn tentait de créer son socket de contrôle sous le répertoire utilisateur non inscriptible `/nonexistent` : `XDG_RUNTIME_DIR` pointe désormais vers `/tmp/gunicorn`, appartenant à l'utilisateur non-root ; les journaux confirment l'écoute du socket sans erreur de permissions.
- GitHub Actions avait fait évoluer `ubuntu-latest` vers Ubuntu 26.04, image sans Python 3.14.0 dans `actions/python-versions` : les trois jobs sont épinglés sur Ubuntu 24.04 et un test empêche le retour de l'alias flottant.
- Configurations TypeScript/ESLint ajustées pour TypeScript 6, Vitest et Playwright ; les suites ont été rejouées après chaque correction.

### Limites restantes

- Le découpage par routes deviendra nécessaire lorsque les modules métier feront croître le bundle ; aucun avertissement de taille n'est présent sur la fondation actuelle.
- Le workflow GitHub Actions a été exécuté après correction sur le push `d0edabf` : backend, frontend et intégration sont tous terminés avec succès dans l'exécution `46190021639`. Les exécutions rouges antérieures restent visibles dans l'historique GitHub.
- Aucun staging Railway, scan d'image, test de charge, audit OWASP, RBAC ou isolation tenant n'est réalisé dans cette phase.
- Les chaînes FR/EN/AR et la direction RTL sont préparées structurellement ; la localisation complète appartient aux phases produit.

**Statut Phase 01 : PASS — critères locaux atteints, en attente de validation explicite avant la Phase 02.**
