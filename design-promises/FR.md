# Design Promises · Les promesses de design

**Quand l’interface change, sur quoi peut-on toujours compter ?**

Une équipe remplace une fenêtre de confirmation par un bouton « Annuler ». Une personne supprime un album partagé puis annule. Toutes les photos reviennent. Les collaborateurs ont perdu leur accès. Est-ce que l’annulation a fonctionné ?

La réponse dépend de ce que l’équipe a promis de restaurer. C’est cette décision qu’on veut rendre visible, réutilisable et vérifiable.

## À copier dans un agent

> Lis AGENTS.md dans le dossier Design Promises et suis sa procédure en français. Analyse une interaction de mon projet sans modifier mes fichiers. Distingue les faits, les décisions documentées et tes hypothèses. Propose deux interprétations plausibles, puis dessine le plus petit cas où elles divergent. Remplis une fiche avec les sources, les limites et les vérifications possibles. Si un choix reste ouvert, montre ses conséquences et pose-moi une question précise. Indique les contrôles réellement exécutés.

Donne à l’agent le dossier complet et une maquette, un parcours, une spécification ou du code. Pour démarrer sans agent, prends une feuille et suis les cinq étapes.

## Atelier de 30 minutes

| Étape | Question | Exemple |
| --- | --- | --- |
| Promesse · 5 min | Qu’est-ce que je peux faire en confiance ? | Je retrouve ma sélection après un tri. |
| Périmètre · 5 min | Dans quelles conditions ? | Un seul fichier sélectionné, aucun ajout ni retrait. |
| Règle · 5 min | Que peut-on comparer ? | Le numéro de ligne ou l’identité du fichier. |
| Contre-exemple · 7 min | Quand ces lectures divergent-elles ? | J’inverse deux lignes. |
| Vérification · 8 min | Qui tranche et comment vérifier ? | Le responsable du parcours choisit. On compare les identifiants avant et après. |

Dessine deux lignes, Ada puis Ben. Coche Ada. Inverse les lignes. Si la coche reste en haut, Ben est sélectionné. Si elle suit Ada, elle descend. Demande à l’équipe quel fichier sera envoyé. Conserve ce dessin comme test pour la prochaine refonte.

## Fiche à dupliquer

- **Identifiant, version, responsable, statut et source** —
- **Promesse** — Quand … je peux compter sur …
- **Périmètre** — Personnes concernées, début, fin, exclusions.
- **Règles A et B** — Deux lectures observables.
- **Quatre situations** — Réussite, échec, désaccord minimal, hors périmètre.
- **Décision** — Lecture retenue, raison, autorité ou question ouverte.
- **Vérification** — Étapes, résultat observé, limites, date de révision.

Une promesse peut traverser plusieurs écrans. Un composant peut participer à plusieurs promesses. Relie chaque fiche aux parcours et composants concernés.

## Pour aller plus loin

Les [trois exemples](examples/README.md) traitent de la récupération, de la couleur et de la sélection. Le [guide de migration](EVOLUTION.md) aide à comparer deux versions. Les fichiers techniques sont en anglais.

Depuis le dossier du projet, lance `python3 check.py examples/cases.json` avec Python 3.10 ou plus. DIFFER signale un désaccord entre les lectures. OK indique que la lecture B correspond à la décision fictive du scénario, même si celui-ci décrit une violation.

Avec Lean 4.19.0, lance `lean Promises.lean`. Une preuve porte sur les définitions du modèle. Il reste à observer l’interface et à vérifier avec les personnes concernées que la promesse répond à leur besoin.
