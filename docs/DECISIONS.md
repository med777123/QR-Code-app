# Registre des décisions

Statuts : **proposé** = choix d'architecture à valider ; **ouvert** = dépend d'une réponse ou étude ; **acté** = exigence explicite du propriétaire.

| ID | Statut | Décision / justification | Réexamen |
| --- | --- | --- | --- |
| D-001 | Acté | Stack imposée : Python/Django/DRF, React/TypeScript/Vite, Tailwind/shadcn/ui/Motion, PostgreSQL, Docker/Compose, GitHub, Railway. | Version/licence exacte avant installation. |
| D-002 | Acté | Trois langues FR/EN/AR RTL ; données métier dans PostgreSQL ; pas d'API IA payante indispensable ; aucune dépense ou production sans autorisation. | Permanent. |
| D-003 | Proposé | Schéma PostgreSQL partagé, `tenant_id`, RLS en refus par défaut et permissions backend. | Prototype d'isolation en phase 2. |
| D-004 | Proposé | Métadonnées en PostgreSQL, binaires en stockage d'objets durable ; sauvegarde coordonnée. | Offre et coût Railway en phase 1. |
| D-005 | Proposé | Sessions sécurisées pour la console, API DRF `/api/v1`, sites publics lus uniquement depuis une révision publiée. | Contrats détaillés en phases 2–4. |
| D-006 | Proposé | OCR local par Tesseract avec validation humaine ; aucune publication directe d'extraction. Tesseract est sous Apache-2.0 selon son [dépôt officiel](https://github.com/tesseract-ocr/tesseract/blob/main/LICENSE). | Langues, qualité et licence de toute la chaîne PDF avant installation. |
| D-007 | Proposé | IA : suggestions réelles par modèle local si la capacité le permet, et éditeur manuel opérationnel. Aucune sortie statique présentée comme IA. | Benchmark qualité, ressources et licence des poids en phase 6. |
| D-008 | Ouvert | Fournisseur de paiement, pays facturés, devises, taxes, politique de remboursement et entité légale. | Avant phase 6. |
| D-009 | Ouvert | Nom de domaine, identité visuelle, proposition de valeur, contenus, plans et prix. | Avant phase 3. |
| D-010 | Ouvert | Budget Railway, stockage, email transactionnel, surveillance, région et exigences de résidence des données. | Avant mise en service. |
| D-011 | Ouvert | Base juridique, consentement analytics, avis, durées de conservation, suppression/export selon marchés réels. | Avant collecte publique. |
| D-012 | Proposé | Django 6.0 avec une version Python compatible et DRF compatible, sous réserve de verrouillage et vérification de sécurité au moment de l'installation. [Django 6.0](https://docs.djangoproject.com/en/6.0/releases/6.0/) prend en charge Python 3.12–3.14 ; [DRF](https://github.com/encode/django-rest-framework/blob/main/pyproject.toml) déclare une licence BSD-3-Clause et la compatibilité Django 6.0. | Phase 1, revalidation des versions publiées. |
| D-013 | Acté Phase 01 | Django 6.0.10 est retenu avec Python 3.14.0 : drf-spectacular 0.30.0 annonce la compatibilité Django jusqu'à 6.0. Django 6.1 n'est pas adopté avant compatibilité déclarée. | Revoir lors d'une mise à niveau coordonnée. |
| D-014 | Acté Phase 01 | TypeScript 6.0.3 est retenu malgré une version majeure plus récente : typescript-eslint 8.74 accepte TypeScript `<6.1`. | Revoir avec une version ESLint compatible. |
| D-015 | Acté Phase 01 | Redis/Celery est un profil optionnel local ; PostgreSQL reste l'unique stockage métier. Les tâches asynchrones ne deviennent métier qu'après conception d'idempotence et de persistance. | Phase métier concernée. |
| D-016 | Acté Phase 02-A | `accounts.CustomUser` devient le modèle d'identité avec UUID et email unique. La base Phase 01 inspectée ne contenait aucun utilisateur ni log admin; une commande transitoire a créé la migration utilisateur avant l'activation de `AUTH_USER_MODEL`. Toute base contenant des identités historiques est refusée et exige une migration dédiée. La conversion de FK Django Admin integer→UUID est explicitement irréversible afin d'interdire un rollback de schéma incohérent. | Avant toute importation d'identités externes. |
| D-017 | Acté Phase 02-A | L'isolation applicative est obligatoire immédiatement. RLS reste complémentaire mais son activation est différée jusqu'à séparation entre rôle propriétaire de migration et rôle runtime non-superuser sans `BYPASSRLS`; l'état actuel est mesuré par `check_rls_readiness`. | Phase 02-B / infrastructure avant production. |
| D-018 | Acté Phase 02-A | Le client sélectionne un tenant par slug public, puis le serveur stocke uniquement l'UUID validé dans la session. Aucun `business_id` fourni par le frontend ne constitue une autorité. | Permanent; revue à chaque nouvel endpoint. |

Ces propositions ne valent pas approbation. Toute nouvelle dépendance reçoit une entrée de version/licence et, si elle touche la sécurité, la facture ou l'isolation, une décision explicite.
