# Progression

## 27 novembre 2026 — phase 0, cadrage

- **État : PASS.** Documents de spécification, architecture et roadmap rédigés ; choix ouverts dans `DECISIONS.md`. Le lancement explicite de la Phase 01 a validé cette porte documentaire.
- Aucun code métier, dépendance installée, infrastructure créée, compte externe connecté ou déploiement réalisé.
- Le dossier initial était vide et sans dépôt Git. Le dépôt a ensuite été initialisé sur `main`, relié à `https://github.com/med777123/QR-Code-app.git`, et le commit documentaire `docs: cadrer ESIX Smart Business 1.0.0 Professional` a été poussé sur GitHub.
- Vérifications documentaires et limitations consignées dans `TEST-REPORT.md`.

## 27–28 novembre 2026 — Phase 01, fondations

- **État : PASS, accepté techniquement sous réserve de la Phase 01-B.** Backend Django/DRF, frontend React/Vite, PostgreSQL, proxy same-origin, OpenAPI, tests et CI sont opérationnels.
- Services indispensables validés healthy ; Redis/Celery validés healthy sous le profil optionnel `async`.
- Persistance PostgreSQL prouvée par insertion et relecture d'un marqueur UUID unique après redémarrage du conteneur, puis nettoyage de la sonde.
- Aucun module métier, donnée fictive, ressource Railway ou déploiement de production n'a été créé.
- La branche `phase-01-project-foundation` a été poussée, puis `main` a été avancée jusqu'à `ca2310b`. Cette publication antérieure précède le workflow désormais imposé : toute nouvelle évolution passe par feature branch, Pull Request, CI et validation avant fusion.

## 28 novembre 2026 — Phase 01-B, acceptation et workflow

- **État : PASS, en attente de validation finale du propriétaire.** Branche dédiée `phase-01b-foundation-acceptance` créée depuis `origin/main` à `ca2310b` dans le worktree existant.
- Git, worktrees et remotes inspectés sans modifier l'autre worktree. Son `main` local est resté à `ec140c3`, neuf commits derrière `origin/main`, conformément à l'interdiction de toucher aux autres worktrees.
- Isolation Docker contrôlée : aucun conteneur privilégié, aucun socket Docker, seul Nginx publie `8088`, réseau `data` interne et volumes persistants dédiés.
- Persistance PostgreSQL confirmée deux fois par UUID relu après redémarrage puis sonde supprimée.
- Tests dans Docker : backend 7/7, frontend 3/3, ESLint, TypeScript, build production et Playwright 2/2. Scan de secrets courant et historique : aucun motif à haute confiance détecté.
- Deux défauts de workflow corrigés : accès du test CI depuis l'image backend de test et accès Playwright au frontend via le nom interne `proxy`.
- Pull Request [#2](https://github.com/med777123/QR-Code-app/pull/2) ouverte sans fusion ; CI `46197096372` terminée avec succès pour backend, frontend et intégration.
- Aucun module métier, merge `main`, déploiement Railway ou dépense n'a été réalisé.

## Prochaine porte

Obtenir la validation explicite du propriétaire avant toute fusion de la Pull Request #2 et avant l'implémentation de Phase 02. Le plan Phase 02 peut seulement être relu à ce stade.
