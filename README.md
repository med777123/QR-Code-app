# ESIX Smart Business

Plateforme SaaS multi-tenant pour créer une présence commerciale, publier un catalogue, générer des QR codes dynamiques et mesurer les campagnes. **État actuel : fondations Phase 01 et noyau multi-tenant Phase 02-A implémentés sur feature branch.** Les modules produit restent à développer et aucun déploiement n'a été effectué.

Version visée : `1.0.0 Professional` · Marché international · FR / EN / AR RTL.

## Documents de référence

- [Produit et périmètre](docs/PRD.md)
- [Architecture](docs/ARCHITECTURE.md) et [schéma des données](docs/DATABASE-SCHEMA.md)
- [ERD Phase 02-A](docs/ERD.md), [conventions API](docs/API-CONVENTIONS.md) et [évaluation RLS](docs/RLS-EVALUATION.md)
- [Design system](docs/DESIGN-SYSTEM.md) et [contrat API](docs/API.md)
- [Sécurité](docs/SECURITY.md)
- [Roadmap et portes de validation](docs/ROADMAP.md)
- [Décisions ouvertes](docs/DECISIONS.md), [progression](docs/PROGRESS.md) et [tests](docs/TEST-REPORT.md)
- [Coûts](docs/COST-ESTIMATION.md), [déploiement Railway](docs/RAILWAY-DEPLOYMENT.md) et [checklist de release](docs/RELEASE-CHECKLIST.md)

## Démarrage local

Prérequis : Docker Desktop avec Docker Compose v2.

```powershell
Copy-Item .env.example .env
docker compose up -d --build --wait
Invoke-RestMethod http://127.0.0.1:8088/api/v1/ready/
```

Interface : `http://127.0.0.1:8088/` · OpenAPI : `/api/v1/schema/` · Swagger UI : `/api/v1/docs/`.

Le profil asynchrone reste optionnel : `docker compose --profile async up -d --wait`. Les variables de `.env.example` sont uniquement des exemples locaux et doivent être remplacées ; `.env` est ignoré par Git.

## Validation

```powershell
docker compose -f docker-compose.yml -f docker-compose.test.yml build backend-test frontend-test e2e-test
docker compose -f docker-compose.yml -f docker-compose.test.yml run --rm backend-test pytest tests -q
docker compose -f docker-compose.yml -f docker-compose.test.yml run --rm frontend-test npm test
docker compose -f docker-compose.yml -f docker-compose.test.yml run --rm e2e-test
```

Les environnements utilisent `config.settings.development`, `config.settings.testing` et `config.settings.production`. Les overrides Compose sont dans `infrastructure/docker/`. La cible production exige explicitement les secrets et domaines, et n'est pas déployée automatiquement.
