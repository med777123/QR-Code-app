# Checklist de release 1.0.0 Professional

État : grille future, **aucune case cochée**.

## Produit

- [ ] Les 26 modules ont chacun un parcours réel complet et une preuve de recette.
- [ ] Landing, offres et CTA utilisent des données réelles et sont validés commercialement.
- [ ] FR, EN et AR RTL sont revus ; mobile, clavier, lecteur d'écran et contrastes sont vérifiés.
- [ ] Aucun bouton sans action, donnée fictive ou sortie IA simulée n'est visible.

## Technique et sécurité

- [ ] Build et tests backend/frontend/contrats/E2E passent sur le commit candidat.
- [ ] Isolation inter-tenant et RBAC sont prouvés au niveau API, PostgreSQL, worker, fichiers et export.
- [ ] Scans de dépendances, images et secrets sont propres ; licences et versions sont inventoriées.
- [ ] Paiements bac à sable, webhooks, abonnements et factures sont réconciliés ; configuration réelle validée avant activation.
- [ ] Sauvegardes et restauration complète sont démontrées ; RPO/RTO mesurés.
- [ ] Performance, accessibilité, charge, alertes et journaux sont mesurés ; incidents et rollback documentés.

## Gouvernance

- [ ] Documentation et limites à jour ; rapport PASS / FAIL / PARTIAL / BLOCKED avec résultats réels.
- [ ] Coût de production approuvé, secrets et domaines contrôlés.
- [ ] Approbation explicite du propriétaire pour le déploiement de production.
