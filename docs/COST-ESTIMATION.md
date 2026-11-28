# Estimation des coûts et garde budgétaire

État : hypothèses, aucun achat ni service provisionné. Les montants changent ; revalider avant toute dépense.

Phase 01 : aucune dépense ni ressource payante engagée. Les images, bibliothèques et outils utilisés localement sont open source. Le workflow GitHub Actions consommera le quota du compte lorsqu'il sera poussé et exécuté ; vérifier le quota disponible avant une utilisation intensive.

## Postes prévus

| Poste | Hypothèse de départ | Déclencheur de coût |
| --- | --- | --- |
| Code et outils open source | Développement local sans frais de licence connus pour les éléments retenus ; vérifier chaque dépendance et ses sous-dépendances. | Temps de développement, hébergement et support. |
| Railway | API, frontend, worker, PostgreSQL, stockage et trafic facturés selon utilisation et plan. La [page officielle](https://railway.com/pricing) affiche un palier Free avec crédit mensuel limité, Hobby à partir de 5 USD d'usage minimum et Pro à partir de 20 USD ; ces valeurs ne constituent pas un devis. | Provisionnement, ressources et dépassement de crédits. |
| Domaine | Prix variable selon TLD et registraire. | Achat/renouvellement. |
| Email | Dépend du fournisseur, volume et réputation d'envoi. | Activation et dépassement de quota. |
| Paiements | Frais par transaction, pays, devise et litige variables. | Contrat fournisseur et transactions. |
| IA locale | Pas de facture API obligatoire ; CPU/RAM/GPU et stockage des poids peuvent coûter sensiblement. | Choix du modèle et dimensionnement. |
| Sauvegarde / observabilité | Stockage supplémentaire et trafic possibles. Les [sauvegardes Railway](https://docs.railway.com/volumes/backups) sont incrémentales et leur stockage propre est facturé. | Activation et rétention. |

## Méthode de chiffrage avant phase 7

Mesurer sur staging : CPU/RAM-heures par service, Go-mois PostgreSQL et objets, sauvegardes, trafic sortant, emails, volume de transactions et coût OCR/IA par document. Simuler trois scénarios (faible, nominal, pic) et ajouter une réserve ; consigner le calcul et les prix datés. Fixer alertes et plafonds ; obtenir l'autorisation du propriétaire **avant** toute ressource payante ou déploiement de production. Aucun coût total fiable ne peut être annoncé avant ces mesures et choix de fournisseurs.
