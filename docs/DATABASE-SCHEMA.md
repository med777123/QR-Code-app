# Schéma de données

État : noyau identité/tenant/abonnement/audit Phase 02-A migré; les domaines ultérieurs restent conceptuels.

| Domaine | Entités principales | Clés et invariants |
| --- | --- | --- |
| Identité | `user`, `session`, `tenant`, `membership`, `invitation`, `role`, `permission` | Email unique normalisé ; membership unique `(tenant_id,user_id)` ; invitation expirante et usage unique. |
| SaaS | `plan`, `plan_entitlement`, `subscription`, `usage_counter` | Plans versionnés ; droits calculés côté serveur ; transitions d'état atomiques. |
| Entreprise | `business_profile`, `business_location`, `opening_hours`, `brand_asset` | Un profil actif par tenant ; média rattaché au tenant. |
| Catalogue | `category`, `catalog_item`, `item_media`, `import_job`, `import_candidate` | Produit/service typé ; candidats OCR non publiés avant confirmation ; slug unique par tenant. |
| Publication | `site`, `site_page`, `site_revision`, `verified_domain`, `template`, `design_project` | Révision publiée immuable ; unicité de domaine validé ; projet tenant. |
| QR et marketing | `qr_code`, `qr_destination_revision`, `campaign`, `marketing_asset` | Token public aléatoire unique ; historique de destination ; campagne tenant. |
| Avis | `review`, `review_report`, `moderation_action` | Avis relié à l'objet tenant ; statut et horodatage ; anti-abus. |
| Mesure | `event`, `daily_aggregate`, `consent_record` | Événements minimisés, idempotence par clé ; agrégats recalculables. |
| Finance | `payment_customer`, `invoice`, `payment_event` | ID fournisseur unique ; webhook idempotent ; montants entiers en unité mineure et devise ISO. |
| Exploitation | `notification`, `outbox_event`, `job`, `audit_event`, `backup_record` | Job rejouable ; audit append-only au niveau applicatif ; sauvegarde vérifiable. |

Toutes les entités métier tenant portent `tenant_id NOT NULL`, index composites débutant par `tenant_id` pour les accès fréquents, contraintes d'unicité incluant `tenant_id`, et clés étrangères composites ou validation équivalente empêchant l'association croisée. Les tables globales (utilisateurs, plans, configuration plateforme) ont une politique et un rôle distincts. IDs UUID/ULID opaques pour l'API ; clés internes sans signification métier. Dates en UTC ; montants en entiers ; devise explicite ; `created_at`, `updated_at`, auteur et statut lorsque pertinent.

Les politiques RLS couvriront `USING` et `WITH CHECK` ; le rôle de migration, séparé du rôle d'exécution, possédera les tables. Un test automatisé prouvera que SELECT, INSERT, UPDATE, DELETE, accès par jointure, tâche asynchrone et chemin public ne traversent pas les tenants. La stratégie d'effacement et de conservation sera fixée avant les migrations financières, compte tenu des obligations légales des pays choisis.

## Contraintes Phase 02-A

- UUID pour utilisateurs, entreprises et objets métier; slug public d'entreprise unique.
- Email utilisateur normalisé en minuscules et unicité PostgreSQL insensible à la casse.
- Appartenance unique `(business_id, user_id)` et rôle appartenant au même tenant, validé côté domaine et par triggers PostgreSQL pour memberships/invitations.
- Un seul emplacement principal et un nom d'emplacement unique par entreprise.
- Invitation en attente unique par email normalisé et entreprise; seul le hash du jeton est stocké.
- Un seul abonnement courant (`trialing`, `active`, `past_due`) par entreprise, fin postérieure au début et trigger interdisant un historique relié à l'abonnement d'un autre tenant.
- `AuditLog` append-only au niveau du modèle, du queryset et d'un trigger PostgreSQL bloquant `UPDATE`/`DELETE`.
- La transition Phase 01 convertit `django_admin_log.user_id` vers UUID et retargete sa FK vers `accounts_customuser`, tout en conservant la FK `content_type`.
- Les managers conventionnels `objects` des modèles tenant refusent les requêtes non scopées; `all_objects` est explicite et réservé aux services internes validant le tenant.
- Index tenant-first pour emplacements, appartenances, invitations, abonnements, historiques et audits.

Le diagramme relationnel exécutable est dans [ERD.md](ERD.md).
