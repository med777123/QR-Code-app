# ESIX Smart Business

Plateforme SaaS multi-tenant pour créer une présence commerciale, publier un catalogue, générer des QR codes dynamiques et mesurer les campagnes. **État actuel : fondations techniques Phase 01 implémentées et validées localement.** Aucun module métier n'est encore développé et aucun déploiement n'a été effectué.

Version visée : `1.0.0 Professional` · Marché international · FR / EN / AR RTL.

## Documents de référence

- [Produit et périmètre](docs/PRD.md)
- [Architecture](docs/ARCHITECTURE.md) et [schéma des données](docs/DATABASE-SCHEMA.md)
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
./scripts/verify-foundation.ps1
cd frontend
npm run test:e2e
```

Les environnements utilisent `config.settings.development`, `config.settings.testing` et `config.settings.production`. Les overrides Compose sont dans `infrastructure/docker/`. La cible production exige explicitement les secrets et domaines, et n'est pas déployée automatiquement.
