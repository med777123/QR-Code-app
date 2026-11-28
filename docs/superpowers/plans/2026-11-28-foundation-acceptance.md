# Foundation Acceptance and Workflow Alignment Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Valider par des preuves reproductibles l'isolation et la qualité des fondations de Phase 01, aligner le workflow permanent, puis préparer la Phase 02 sans l'implémenter.

**Architecture:** La validation reste dans le worktree existant et n'altère aucun autre projet. Les contrôles combinent inspection Git, rendu Docker Compose, état runtime Docker, tests existants et GitHub Actions; seuls la documentation et le plan de Phase 02 sont modifiés.

**Tech Stack:** Git, Docker Compose, PostgreSQL, Django/pytest/Ruff, React/Vitest/Playwright, GitHub Actions, Markdown.

**Spec:** Demande propriétaire « Phase 01-B: Foundation Acceptance and Workflow Alignment » et `AGENTS.md`.

## Global Constraints

- Préserver tous les fichiers, commits, worktrees et volumes existants.
- Ne pas utiliser `git reset --hard`, `git push --force`, `docker system prune`, `docker volume prune` ou `docker compose down -v`.
- Ne pas fusionner `main`, déployer Railway ou engager de dépense.
- Exécuter les dépendances et tests applicatifs dans Docker quand une cible Docker existe.
- Ne commencer aucun développement métier de Phase 02.

## Review Focus

- Un port de données publié sur l'hôte doit faire échouer l'acceptation.
- Un montage du socket Docker ou un conteneur privilégié doit faire échouer l'acceptation.
- Un secret suivi par Git doit être signalé sans afficher sa valeur.
- Une persistance déclarée sans marqueur relu après redémarrage PostgreSQL doit être rejetée.
- Une CI historique verte ne remplace pas la CI de la branche d'acceptation.

---

### Task 1: État Git et inventaire immuable

**Files:**
- Modify: aucun

**Interfaces:**
- Consumes: worktree `M:/QR Code app/.worktrees/ESIX-SMART-BUSINESS`
- Produces: SHAs local/distant, branches, worktrees, remotes et état de propreté observés

- [ ] Vérifier `git status`, branches, worktrees, remotes et SHAs sans modifier les autres worktrees.
- [ ] Créer `phase-01b-foundation-acceptance` depuis `origin/main` dans le worktree courant.
- [ ] Consigner l'écart éventuel entre `main` local et `origin/main` sans le corriger hors du worktree courant.

### Task 2: Isolation Docker et persistance

**Files:**
- Modify: aucun

**Interfaces:**
- Consumes: `docker-compose.yml` et overrides sous `infrastructure/docker/`
- Produces: preuves sur réseaux, volumes, ports, privilèges, socket Docker, utilisateurs et persistance PostgreSQL

- [ ] Valider les rendus Compose development, testing et production.
- [ ] Inspecter les conteneurs, réseaux, volumes, ports, montages, privilèges et utilisateurs effectifs.
- [ ] Vérifier que seul le proxy publie un port hôte et qu'aucun socket Docker n'est monté.
- [ ] Insérer un UUID technique, redémarrer uniquement PostgreSQL, relire le même UUID puis supprimer la sonde.

### Task 3: Secrets, tests et CI existante

**Files:**
- Modify: aucun

**Interfaces:**
- Consumes: fichiers suivis, suites existantes et API GitHub Actions
- Produces: résultats réels Ruff/pytest, ESLint/TypeScript/Vitest/build, Playwright et dernière CI

- [ ] Scanner les fichiers suivis pour les fichiers d'environnement, clés privées et formats de jetons connus sans imprimer de secret.
- [ ] Exécuter les tests backend et frontend via l'override Compose de test.
- [ ] Exécuter Playwright contre la stack same-origin et vérifier les endpoints.
- [ ] Vérifier la dernière exécution GitHub Actions de `main` et ses trois jobs.

### Task 4: Documentation et préparation de Phase 02

**Files:**
- Modify: `AGENTS.md`
- Modify: `docs/PROGRESS.md`
- Modify: `docs/ROADMAP.md`
- Modify: `docs/TEST-REPORT.md`
- Modify: `docs/ARCHITECTURE.md`
- Modify: `docs/SECURITY.md`
- Create: `docs/ENVIRONMENT-ISOLATION.md`
- Create: `docs/DEVELOPMENT-WORKFLOW.md`
- Create: `docs/superpowers/plans/2026-11-28-phase-02-identity-isolation.md`

**Interfaces:**
- Consumes: preuves des Tasks 1 à 3
- Produces: workflow permanent, rapport d'acceptation et plan non exécuté de Phase 02

- [ ] Inscrire les règles permanentes de branche, Docker, PR, CI, non-fusion et non-déploiement dans `AGENTS.md`.
- [ ] Documenter l'isolation réellement observée, ses limites et les commandes de vérification.
- [ ] Corriger les mentions Git obsolètes et enregistrer le verdict réel de Phase 01-B.
- [ ] Préparer le plan Phase 02 sans écrire de code métier.

### Task 5: Vérification, publication et revue GitHub

**Files:**
- Modify: uniquement les documents listés à la Task 4 et ce plan

**Interfaces:**
- Consumes: branche d'acceptation vérifiée
- Produces: commit descriptif, branche distante, Pull Request et CI observée

- [ ] Relire les exigences et exécuter les vérifications finales complètes.
- [ ] Vérifier `git diff --check` et l'absence de changements hors périmètre.
- [ ] Créer un commit descriptif et pousser uniquement la feature branch.
- [ ] Créer une Pull Request vers `main`, sans la fusionner.
- [ ] Attendre GitHub Actions et rapporter PASS, FAIL, PARTIAL ou BLOCKED à partir des résultats terminaux.
