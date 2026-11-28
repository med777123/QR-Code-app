# Plan de déploiement Railway

État : procédure cible, **aucun déploiement effectué**.

La Phase 01 fournit des images multi-stage, des healthchecks et des réglages production utilisables comme base Railway. Aucun projet, service, base, domaine ou variable Railway n'a été créé ; cette absence de mutation externe est volontaire jusqu'à approbation et validation du budget.

## Environnements et services

Développement local via Docker Compose. Staging Railway isolé de la production ; production seulement après approbation spécifique. Services cibles : frontend statique/serveur, API Django, worker, PostgreSQL et stockage d'objets durable adapté. Les services partagent uniquement les variables nécessaires, sur réseau privé quand disponible. Les migrations utilisent un rôle distinct du rôle applicatif.

## Séquence de mise en place

1. Valider budget, région, domaine, offres Railway actuelles et exigences de résidence ; vérifier capacité des services/volumes et stratégie de stockage d'objets.
2. Créer staging, configurer secrets, TLS, domaines, PostgreSQL, sauvegardes et permissions ; documenter les coûts réellement constatés.
3. Construire images reproductibles et exécuter les scans, tests, migrations et vérifications de santé dans GitHub Actions.
4. Déployer staging, lancer tests de parcours et de reprise ; observer les métriques et fixer les alertes.
5. Préparer plan de retour arrière, fenêtre de migration et vérifications post-déploiement. Demander l'approbation de production, puis déployer et contrôler.

Les [sauvegardes Railway](https://docs.railway.com/volumes/backups) peuvent être planifiées quotidiennement, hebdomadairement et mensuellement ; les durées de rétention et coûts exacts doivent être revérifiés. Une sauvegarde de volume seule ne prouve pas la restauration complète des médias et secrets : un exercice de restauration sur environnement isolé est obligatoire. Le plan de reprise doit couvrir migration ratée, rollback d'image, compatibilité de schéma et perte de stockage d'objets.
