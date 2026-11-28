# Workflow de développement

Ce workflow est obligatoire après l'acceptation des fondations.

## Cycle d'une évolution

1. Vérifier que le worktree courant est propre et récupérer l'état distant sans modifier un autre worktree.
2. Créer une feature branch dédiée depuis `origin/main`.
3. Développer dans Docker ; installer et exécuter les dépendances dans les images ou conteneurs du projet, jamais globalement sur l'hôte.
4. Écrire ou adapter les tests avant le correctif lorsque le changement modifie un comportement.
5. Exécuter les linters, tests, builds et contrôles de sécurité applicables localement.
6. Mettre à jour la documentation et le rapport de tests avec uniquement les résultats observés.
7. Créer un commit descriptif, pousser uniquement la feature branch et ouvrir une Pull Request vers `main`.
8. Attendre GitHub Actions et examiner tous les jobs. Une CI historique ou une exécution annulée ne vaut pas PASS.
9. Demander la validation du propriétaire. Ne jamais fusionner `main` avant cette validation.
10. Après fusion autorisée, synchroniser chaque worktree concerné sans écraser de modification locale.

## Commandes de base

```powershell
git status --short --branch
git fetch origin
git switch -c feature/<module> origin/main

docker compose up -d --build --wait
docker compose --profile async up -d --wait

$testProject = "esix-tests-$PID"
docker compose -p $testProject -f docker-compose.yml -f infrastructure/docker/compose.testing.yml run --rm --build backend
docker compose -p $testProject -f docker-compose.yml -f infrastructure/docker/compose.testing.yml run --rm --build frontend
```

Le nom du projet de test doit être unique et ses ressources vérifiées avant nettoyage. Ne jamais employer `down -v` ou un prune pour simplifier ce nettoyage.

## GitHub

- Une branche par module ou changement cohérent.
- Une Pull Request décrit le périmètre, les migrations, les risques, les tests réellement exécutés et les limitations.
- Actions GitHub doivent rester épinglées par SHA et les permissions minimales.
- Aucun job de déploiement production n'est ajouté ou exécuté sans approbation.

## Interdictions permanentes

Sans autorisation explicite et spécifique : `git reset --hard`, `git push --force`, `docker system prune`, `docker volume prune`, `docker compose down -v`, fusion de `main`, déploiement Railway, achat ou création de ressource payante.
