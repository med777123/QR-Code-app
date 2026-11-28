# ESIX Smart Business — règles permanentes

Version cible : **1.0.0 Professional**. Projet : SaaS multi-tenant international. Langues : français, anglais, arabe avec interface RTL.

## Mandat

- Construire une version professionnelle commercialisable, sécurisée, maintenable et prête pour la production ; aucun substitut simulé à une fonction annoncée.
- La landing page est une priorité commerciale : premium, dynamique, interactive, rapide, accessible et orientée conversion.
- Toutes les actions visibles doivent fonctionner et les données métier doivent persister dans PostgreSQL exclusivement. Aucun contenu fictif en production.
- Appliquer l'isolation stricte des tenants et les autorisations côté backend ; vérifier chaque accès, y compris fichiers, tâches et parcours publics.
- Utiliser Python, Django, Django REST Framework, React, TypeScript, Vite, Tailwind CSS, shadcn/ui, Motion, PostgreSQL, Docker, Docker Compose, GitHub et Railway.
- Privilégier des bibliothèques maintenues, open source et gratuites ; vérifier version, licence et compatibilité avant chaque installation ou mise à niveau.
- Ne pas rendre une API IA payante indispensable. Signaler honnêtement une capacité indisponible ; ne pas la simuler.
- Ne pas engager de dépenses sans autorisation, exposer des secrets, modifier d'autres projets ni déployer en production sans approbation explicite.
- Ne jamais annoncer un test réussi sans l'avoir exécuté et ne jamais supprimer un test pour masquer un défaut.

## Gouvernance par phase

À la fin de chaque phase : exécuter les vérifications applicables, corriger les erreurs bloquantes, rapporter les résultats réellement observés et les limites, mettre la documentation à jour, préparer un commit Git descriptif, donner un statut **PASS / FAIL / PARTIAL / BLOCKED**, puis attendre la validation du propriétaire avant la phase suivante. Aucun développement métier ne commence avant validation de la phase de conception.

Les décisions structurantes et les inconnues sont suivies dans [docs/DECISIONS.md](docs/DECISIONS.md). Les critères de sortie et les dépendances de phase sont dans [docs/ROADMAP.md](docs/ROADMAP.md). Les plans de tests sont des intentions tant qu'ils ne figurent pas comme exécutés dans [docs/TEST-REPORT.md](docs/TEST-REPORT.md).

## Workflow permanent

- Travailler dans le worktree isolé existant et ne jamais déplacer ou supprimer un autre worktree sans demande explicite.
- Créer une feature branch dédiée depuis `origin/main` pour chaque module ou changement cohérent ; ne pas développer directement sur `main`.
- Développer et exécuter les dépendances dans Docker. Les installations globales sur l'hôte sont interdites ; les outils hôte déjà présents servent uniquement à l'orchestration quand aucune cible conteneurisée n'existe.
- Exécuter localement les linters, tests, builds et contrôles applicables avant tout push. Un résultat historique ne remplace pas une nouvelle exécution après modification.
- Pousser uniquement la feature branch, créer une Pull Request vers `main`, puis attendre et vérifier GitHub Actions.
- Ne jamais fusionner ou pousser directement vers `main` sans validation explicite du propriétaire.
- Ne jamais déployer sur Railway, créer une ressource payante ou engager une dépense sans autorisation explicite.
- Préserver les fichiers et commits existants. Ne jamais masquer un défaut en supprimant un test ou en réécrivant l'historique.

Sans autorisation explicite et spécifique, ne jamais exécuter `git reset --hard`, `git push --force`, `docker system prune`, `docker volume prune` ou `docker compose down -v`. Les ressources temporaires créées par une vérification peuvent être supprimées seulement après contrôle de leur nom et de leurs labels, sans toucher aux volumes persistants du projet.
