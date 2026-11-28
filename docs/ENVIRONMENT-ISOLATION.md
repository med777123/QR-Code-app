# Isolation de l'environnement

État vérifié le 28 novembre 2026 dans `M:/QR Code app/.worktrees/ESIX-SMART-BUSINESS`. Ce document décrit les preuves observées ; il ne constitue pas une certification de sécurité.

## Périmètre Git

- Worktree applicatif conservé à son emplacement existant.
- Branche d'acceptation : `phase-01b-foundation-acceptance`, créée depuis `origin/main` à `ca2310b`.
- Le worktree racine `M:/QR Code app` et son `main` local ancien ne sont ni déplacés, ni modifiés, ni supprimés.
- Remote unique observé : `origin=https://github.com/med777123/QR-Code-app.git`.

## Périmètre Docker

Le projet Compose porte le nom `esix-smart-business`. Ses ressources persistantes utilisent ce préfixe :

- réseaux `esix-smart-business_data` et `esix-smart-business_edge` ;
- volumes `esix-smart-business_esix_postgres_data`, `esix-smart-business_esix_redis_data` et `esix-smart-business_esix_static_data` ;
- conteneurs `esix-smart-business-<service>-1`.

`data` est un réseau interne sans accès entrant direct depuis l'hôte. `edge` transporte les flux proxy/frontend/backend. Le seul binding hôte est `0.0.0.0:8088 -> proxy:8080`. PostgreSQL, Redis, backend, frontend et Celery ne publient aucun port.

## Montages et privilèges

Aucun service n'est privilégié et aucun montage ne cible `/var/run/docker.sock`. Les montages persistants se limitent aux données PostgreSQL, Redis et fichiers statiques ; Nginx reçoit sa configuration en lecture seule. Le workflow CI monté par l'override de test est également en lecture seule.

Utilisateurs des processus observés :

| Service | Identité effective observée |
| --- | --- |
| Backend | `esix` UID 100 |
| Celery | `esix` UID 100 |
| Frontend | `node` UID 1000 |
| PostgreSQL | processus principal UID 70 |
| Redis | processus principal UID 999 |
| Nginx | master root, workers `nginx` |

Les root filesystems sont encore inscriptibles et aucun `cap_drop` explicite n'est configuré. Le master Nginx root et ces permissions sont des limites de durcissement à traiter avant release.

## Tests isolés

Les suites Compose utilisent un nom de projet dédié, par exemple `esix-phase01b-tests`, afin de ne pas recréer les conteneurs ou volumes de développement. Après test, les conteneurs et réseaux temporaires sont arrêtés avec `docker compose down` sans `-v`; seuls les volumes dont le nom et le label correspondent exactement au projet temporaire peuvent ensuite être supprimés explicitement. Aucun prune n'est autorisé.

Playwright s'exécute dans l'image officielle correspondant à la version verrouillée. Le dépôt est monté en lecture seule, tandis que `node_modules` et les artefacts sont placés en mémoire temporaire ou sous `/tmp`.

## Vérifications reproductibles

```powershell
docker compose --profile async up -d --wait
docker compose --profile async ps
docker network inspect esix-smart-business_data esix-smart-business_edge
docker volume inspect esix-smart-business_esix_postgres_data esix-smart-business_esix_redis_data esix-smart-business_esix_static_data
./scripts/verify-foundation.ps1
```

Avant toute suppression temporaire, vérifier explicitement `com.docker.compose.project`. Les commandes `docker system prune`, `docker volume prune` et `docker compose down -v` sont interdites sans autorisation spécifique.
