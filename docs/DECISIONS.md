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

Ces propositions ne valent pas approbation. Toute nouvelle dépendance reçoit une entrée de version/licence et, si elle touche la sécurité, la facture ou l'isolation, une décision explicite.
