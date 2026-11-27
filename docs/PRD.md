# PRD — ESIX Smart Business 1.0.0 Professional

État : **proposition de spécification, à valider** · 27 novembre 2026.

## Vision et utilisateurs

Un commerçant ou prestataire peut gérer sa vitrine, son catalogue, ses QR codes, sa réputation et ses campagnes depuis un seul espace. Un administrateur de la plateforme gère les comptes clients, les offres, les incidents et les audits. Les visiteurs consultent les sites publics sans compte et peuvent donner un avis selon une politique anti-abus.

Personas : propriétaire d'entreprise, collaborateur autorisé, super administrateur, visiteur/client, équipe support avec accès limité et audité.

## Parcours prioritaires

1. Un visiteur comprend la valeur de l'offre sur la landing, choisit une formule, crée un compte et une organisation, puis accède à une configuration guidée.
2. Le propriétaire complète son profil, ajoute des produits/services manuellement ou importe un PDF avec aperçu OCR et correction avant publication.
3. Il choisit un modèle, personnalise et publie son site, crée des QR codes persistants vers un lien résolu par le serveur, puis suit les scans et les conversions.
4. Il lance une campagne avec destination et période explicites, génère son kit marketing et suit des métriques attribuables.
5. Il consulte avis, notifications, abonnement, factures et journal d'activité. Le super administrateur peut gérer les organisations et intervenir avec traçabilité.

## Exigences fonctionnelles par domaine

| Modules | Résultat attendu et condition d'acceptation |
| --- | --- |
| 1 Landing SaaS | Contenu commercial administrable, pages FR/EN/AR, tarifs issus des offres publiées, formulaires opérationnels, CTA mesurables, SEO et performance. |
| 2–3 Super admin / clients | Recherche, statut, suspension et suivi des comptes/organisations ; chaque action sensible est autorisée et auditée. |
| 4–5 Auth / RBAC / tenants | Inscription, connexion, récupération, vérification, invitations, rôles et permissions ; impossibilité de lire ou modifier un autre tenant. |
| 6, 21 Abonnement / facturation | Plans, droits, périodes, changement et annulation, factures, paiements et webhooks idempotents ; fournisseur à valider avant réalisation. |
| 7–8 Dashboard / profil | Indicateurs réels, paramètres, horaires, adresses, identité de marque et statut de publication persistés. |
| 9–10 Catalogue / PDF OCR | CRUD, catégories, variantes simples, médias, publication, import PDF asynchrone, extraction locale et validation humaine avant insertion. |
| 11–12 Studio IA / modèles | Éditeur de composition, suggestions calculées ou modèle local réellement exécuté, prévisualisation et historique ; aucune sortie fictivement attribuée à l'IA. |
| 13 Site public | Domaine/sous-domaine validé, pages publiées, catalogue, contact et confidentialité ; prévisualisation isolée. |
| 14–16 QR dynamique / Wi-Fi / Google Review | QR encodant une URL stable ou un payload Wi-Fi conforme ; redirection modifiable pour QR dynamique, destination Google contrôlée, téléchargement PNG/SVG et suivi des scans applicables. |
| 17 Avis produits/services | Collecte, modération, signalement et politique anti-spam ; avis attribués au bon tenant et objet. |
| 18–20 Kit / analytics / campagnes | Export visuel, liens de campagne, événements dédupliqués, filtres et rapports ; indicateurs définis et consentement respecté. |
| 22–24 Notifications / sécurité / reprise | Notifications internes et email réel après configuration, journal d'audit immuable par l'application, sauvegardes, restauration répétée et preuve de reprise. |
| 25–26 CI/CD / Railway | Build, analyse, tests, migrations contrôlées, staging, déploiement approuvé, supervision et rollback documenté. |

## Exigences non fonctionnelles et critères de sortie

- Localisation complète, dates/nombres/devises formatés par locale ; arabe RTL testé sur les parcours essentiels. Interface clavier, contraste et états d'erreur conformes à WCAG 2.2 AA comme cible de recette.
- Objectifs initiaux à confirmer par mesure : disponibilité mensuelle 99,9 % après mise en production ; p95 API interactive < 500 ms hors tâches longues ; LCP landing < 2,5 s en mobile de test ; restauration avec RPO ≤ 24 h et RTO ≤ 4 h.
- TLS, CSP, contrôle des téléchargements, quotas, protection contre abus, suppression/export des données, durées de rétention configurables ; obligations juridiques locales à confirmer selon marchés réellement lancés.
- Aucune donnée métier hors PostgreSQL. Fichiers binaires dans un stockage d'objets durable avec métadonnées, propriétaires et autorisations dans PostgreSQL ; pas de stockage permanent dans le conteneur.
- Une fonction n'est « livrée » qu'après parcours réel de bout en bout, contrôle d'accès, persistance, erreurs et tests. Les intégrations externes exigent de vrais comptes de test et webhooks vérifiés.

## Limites de la présente phase

Les détails de prix, pays de lancement, prestataire de paiement, canal email, noms de domaine et budget d'exploitation restent à décider. Ils conditionnent la recette commerciale et le déploiement. Voir [DECISIONS.md](DECISIONS.md).
