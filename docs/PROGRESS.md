# Progression

## 27 novembre 2026 — phase 0, cadrage

- **État : PARTIAL, en attente de validation du propriétaire.** Documents de spécification, architecture et roadmap rédigés ; choix ouverts dans `DECISIONS.md`.
- Aucun code métier, dépendance installée, infrastructure créée, compte externe connecté ou déploiement réalisé.
- Le dossier initial était vide et sans dépôt Git. Le dépôt a ensuite été initialisé sur `main`, relié à `https://github.com/med777123/QR-Code-app.git`, et le commit documentaire `docs: cadrer ESIX Smart Business 1.0.0 Professional` a été poussé sur GitHub.
- Vérifications documentaires et limitations consignées dans `TEST-REPORT.md`.

## 27–28 novembre 2026 — Phase 01, fondations

- **État : PASS, validée pour ouvrir la Phase 02-A.** Backend Django/DRF, frontend React/Vite, PostgreSQL, proxy same-origin, OpenAPI, tests et CI sont opérationnels.
- Services indispensables validés healthy ; Redis/Celery validés healthy sous le profil optionnel `async`.
- Persistance PostgreSQL prouvée par insertion et relecture d'un marqueur UUID unique après redémarrage du conteneur, puis nettoyage de la sonde.
- Aucun module métier, donnée fictive, ressource Railway ou déploiement de production n'a été créé.
- La branche `phase-01-project-foundation` a été poussée puis intégrée jusqu'au commit `ca2310b` sur `origin/main`. La PR d'acceptation Phase 01-B reste séparée et non fusionnée; aucun historique n'a été réécrit.

## 29 novembre 2026 — Phase 02-A, noyau multi-tenant

- Branche `feature/02a-multi-tenant-core` créée depuis le dernier commit intégré `origin/main` (`ca2310b`).
- Base persistante inspectée avant changement : 18 migrations Django, zéro ligne `auth_user`, zéro ligne `django_admin_log`.
- `accounts.CustomUser` UUID/email a été préparé avec les réglages transitoires puis activé sans supprimer les tables ou volumes existants.
- Modèles entreprise, localisation, profil, membership, invitation, RBAC, abonnement/historique et audit migrés dans PostgreSQL.
- Tenant context serveur, permissions backend, querysets tenant, isolation média/export/job et endpoints business/location implémentés.
- Tests Docker multi-tenant : 13 scénarios ciblés puis 22 tests backend complets réussis; transition réelle Django Admin integer→UUID, OpenAPI strict, frontend (3 Vitest) et Playwright (2 tests) validés dans Docker.
- RLS évalué : le rôle actuel `esix_app` est superuser, propriétaire et `BYPASSRLS`; l'activation effective est reportée à la séparation des rôles en 02-B.
- Six services runtime healthy; volume média dédié testé après redémarrage; base persistante à 37 migrations et sans donnée métier fictive.
- PR GitHub `#3` ouverte. La première CI (`46272758650`) a détecté un rejet HTTP 403 du host Docker `proxy` par Vite; la correction a été reconstruite puis validée par Vitest (`3 passed`) et Playwright (`2 passed`) dans Docker. La CI de confirmation reste à obtenir.
- Aucun merge, déploiement Railway, ressource payante ou dépense.

## Prochaine porte

Obtenir la CI GitHub Actions verte de confirmation sur la PR `#3`, puis attendre la validation du propriétaire. Ne pas commencer 02-B ni fusionner `main` sans cette validation.
