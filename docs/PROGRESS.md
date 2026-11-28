# Progression

## 27 novembre 2026 — phase 0, cadrage

- **État : PARTIAL, en attente de validation du propriétaire.** Documents de spécification, architecture et roadmap rédigés ; choix ouverts dans `DECISIONS.md`.
- Aucun code métier, dépendance installée, infrastructure créée, compte externe connecté ou déploiement réalisé.
- Le dossier initial était vide et sans dépôt Git. Le dépôt a ensuite été initialisé sur `main`, relié à `https://github.com/med777123/QR-Code-app.git`, et le commit documentaire `docs: cadrer ESIX Smart Business 1.0.0 Professional` a été poussé sur GitHub.
- Vérifications documentaires et limitations consignées dans `TEST-REPORT.md`.

## 27–28 novembre 2026 — Phase 01, fondations

- **État : PASS, en attente de validation du propriétaire.** Backend Django/DRF, frontend React/Vite, PostgreSQL, proxy same-origin, OpenAPI, tests et CI sont opérationnels.
- Services indispensables validés healthy ; Redis/Celery validés healthy sous le profil optionnel `async`.
- Persistance PostgreSQL prouvée par insertion et relecture d'un marqueur UUID unique après redémarrage du conteneur, puis nettoyage de la sonde.
- Aucun module métier, donnée fictive, ressource Railway ou déploiement de production n'a été créé.
- Commits de travail préparés sur la branche isolée `phase-01-project-foundation`; aucun push ni fusion n'a été effectué.

## Prochaine porte

Validation explicite de la Phase 01 par le propriétaire. La Phase 02 (identité, RBAC et isolation multi-tenant) ne doit pas commencer avant cette validation.
