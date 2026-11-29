# Roadmap et portes de validation

Les phases sont séquentielles. Chaque sortie impose tests/vérifications réels, corrections bloquantes, documentation mise à jour, commit descriptif préparé, rapport PASS / FAIL / PARTIAL / BLOCKED et **validation du propriétaire avant la phase suivante**. Les durées sont des ordres de grandeur, pas des engagements.

| Phase | Livrable vérifiable | Critère de sortie principal |
| --- | --- | --- |
| 0 — Cadrage | PRD, architecture, schéma, design, API, sécurité, coûts, plan de déploiement et décisions | Revue documentaire ; inconnues critiques listées ; aucune fonction présentée comme réalisée. |
| 1 — Fondations | Dépôt Git, monorepo, Compose, PostgreSQL, CI, design tokens, i18n, observabilité de base | Build et tests de base réellement exécutés ; staging préparé sans production. |
| 2 — Identité et isolation | Auth, rôles, tenants, super admin minimal, audit | Suite d'isolation inter-tenant et permissions, y compris DB, passe. |
| 3 — Landing commerciale | Landing dynamique FR/EN/AR, parcours inscription, offres publiées, SEO, analytics consentis | CTA bout en bout, accessibilité et performance mesurées. |
| 4 — Espace entreprise | Dashboard, profil, catalogue, médias, site public, modèles | Publication réelle et données persistantes ; accès public correct. |
| 5 — Acquisition | OCR PDF, QR dynamique/Wi-Fi/Google, avis, campagnes, kit, analytics | Import corrigé et publié ; QR résolu ; événements mesurés et dédupliqués. |
| 6 — Studio et monétisation | Studio IA opérationnel selon capacité validée, abonnements, paiement, facturation, notifications | Modèle local testé ou fonctionnalité explicitement suspendue ; paiements réels en bac à sable et webhooks validés. |
| 7 — Durcissement et release | DR, sécurité, charge, observabilité, docs finales, staging et revue release | Restauration démontrée, objectifs de qualité mesurés, approbation distincte avant production. |

Les 26 modules du PRD sont attribués à ces phases ; les dépendances critiques sont 1→2→3/4→5/6→7. La priorité commerciale de la landing n'autorise pas de faux prix ou une inscription décorative : les fondations de la phase 2 précèdent sa mise en service. Une vitrine visuelle peut être conçue pendant le cadrage, sans prétendre être lancée.

## Découpage Phase 02

- **02-A — noyau multi-tenant :** modèles identité/entreprise/RBAC/abonnement/audit, migrations, tenant context, permissions, API minimale et tests IDOR. Implémenté sur feature branch; PR ouverte et CI verte, validation du propriétaire requise avant acceptation.
- **02-B — défense DB et parcours identité :** séparation des rôles PostgreSQL, politiques `FORCE RLS`, tests CRUD/jointures sous rôle runtime, authentification et invitations bout en bout, super admin minimal.

La Phase 02 complète ne sera PASS qu'après 02-B. La fin de 02-A autorise uniquement sa revue; elle n'autorise pas la Phase 03.

Au 28 novembre 2026, les critères techniques de la Phase 01 sont atteints localement. Le passage à la Phase 02 reste bloqué par la porte de validation du propriétaire, conformément à la gouvernance du projet.

## Questions bloquantes avant les phases concernées

- Avant phase 3 : marque, proposition de valeur et contenu commercial, plans/prix et marchés de lancement.
- Avant phase 5 : politique de collecte des avis et des événements, droits sur médias et documents importés.
- Avant phase 6 : fournisseur de paiement, pays/devises, taxes et facturation ; capacité/financement pour modèle IA local ou périmètre exact du studio.
- Avant phase 7 : budget Railway, domaine, email transactionnel, rétention, objectifs RPO/RTO et responsabilité d'exploitation.
