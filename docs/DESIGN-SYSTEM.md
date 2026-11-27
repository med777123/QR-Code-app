# Design system et expérience

État : direction de design à valider, sans maquette ni composants implémentés.

## Principes

Positionnement premium B2B : clarté, preuve de valeur, démonstration rapide. Hiérarchie nette, espaces généreux, typographie lisible, contraste vérifié ; interface sobre avec animations utiles. Les visuels réels ne doivent pas suggérer des clients ou résultats inexistants.

## Landing prioritaire

Séquence proposée : navigation et choix de langue → promesse et CTA « Créer mon espace » → aperçu interactif réel du résultat produit → bénéfices par cas d'usage → fonctionnement en trois étapes → exemples publiables honnêtement identifiés → plans et limites → FAQ → CTA final → informations légales. Les tarifs proviennent de la configuration publiée, aucune valeur codée en dur ou fausse urgence commerciale. Formulaire de contact et inscription reliés au backend, avec confirmation et gestion d'erreur.

## Système visuel

- Tokens sémantiques : `surface`, `text`, `muted`, `primary`, `accent`, `success`, `warning`, `danger`, avec variantes clair/sombre ; valeurs exactes après validation visuelle.
- Typographie compatible latin/arabe, échelle responsive ; icônes avec libellés, pas de couleur seule pour transmettre l'état.
- Composants : boutons, liens, champs, cartes, tableaux, dialogue, navigation, toasts et squelettes, construits avec shadcn/ui et contrôlés au clavier.
- Motion pour transitions brèves et ciblées ; `prefers-reduced-motion` supprime les mouvements non essentiels.
- FR/EN/AR : traductions de contenu et d'interface, `lang`/`dir` corrects, RTL réel (navigation, formulaires, graphiques), formats locaux, contrôle des chaînes longues.

## Recette UX

Mobile 360 px, tablette et desktop ; parcours clavier et lecteur d'écran ; zoom 200 %, contrastes, chargement lent, erreurs de formulaire, état vide réel. Mesurer Core Web Vitals sur la landing avant publication. Les choix de marque (logo, couleurs, police, ton) et la copie commerciale seront validés par le propriétaire avant implémentation finale.
