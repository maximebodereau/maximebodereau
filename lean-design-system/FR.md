# Lean Design System · Du brief à la preuve

Une méthode de Maxime Bodereau pour construire un design system complet à l’échelle de vos parcours, puis vérifier certaines propriétés avec Lean 4.

## Que peut casser un agent IA en redessinant un bouton ?

Vous demandez une barre d’outils plus compacte. L’agent réduit la hauteur du bouton de 44 à 43 px. Sur la maquette, difficile de voir la différence. Dans Folio, 44 px est un minimum choisi par l’équipe. Le contrôle échoue dès que la hauteur déclarée passe sous ce seuil.

| Question | Où chercher la réponse ? |
| --- | --- |
| À quoi ressemble le bouton ? | Dessinez sa forme et sa hiérarchie dans Figma. |
| Que voit-on pendant le chargement ou en cas d’erreur ? | Comparez les états dans un catalogue de composants comme Storybook. |
| Que se passe-t-il si on appuie deux fois sur Entrée ? | Rejouez le scénario dans un test navigateur. |
| Un livre indisponible peut-il devenir empruntable à force d’insister ? | Lean 4 prouve que pour tout nombre de tentatives dans le modèle de Folio, le livre reste indisponible. |

Figma et Storybook illustrent un flux de travail possible. Le kit inclut son propre catalogue HTML.

### Trois erreurs à provoquer dans Folio

Lancez `python3 verification/test_negative.py` après avoir installé les prérequis indiqués plus bas. Le script crée des copies et vérifie que chaque erreur est rejetée par le contrôle attendu. Voici trois des huit cas.

| Changement sur la copie | Pourquoi le contrôle échoue | À examiner dans le navigateur |
| --- | --- | --- |
| Réduire la hauteur du bouton à 43 px | `controls_valid` exige au moins 44 px dans le manifeste de Folio. | Mesurez la cible réelle dans la barre compacte. |
| Donner à `inverse` la couleur de `accent` en thème sombre | `ratios_met` rejette le contraste de 1:1 pour cette paire qui exige 4,5:1. | Passez d’un thème à l’autre et lisez le libellé. |
| Faire passer un livre indisponible à l’état emprunté | `lending_contract` interdit cette transition. | Essayez la souris et le clavier. Un lecteur comprend-il pourquoi il doit attendre ? |

### Deux règles à adapter à votre produit

**Paiement sans découvert.** Sur un solde de 50 €, un montant de 50 € respecte la limite. À 50,01 €, refusez le débit. Dans un modèle en centimes sans frais, exigez que chaque débit accepté laisse un solde positif ou nul. Testez aussi deux validations simultanées côté serveur.

**Publication avec validation éditoriale.** La version 7 est approuvée. Une correction du titre crée la version 8. Si la validation s’applique à une version précise, seule la 7 peut paraître. Essayez de publier la 8 avec l’ancienne approbation. Vérifiez aussi que l’interface explique la nouvelle demande de validation.

Ces deux scénarios demandent leurs propres modèles et tests. Les preuves livrées couvrent [les règles de Folio](verification/README.md).

**À essayer avec un agent IA**

> Rends la barre d’outils de Folio plus compacte. Sur une copie, montre pourquoi une hauteur de 43 px échoue. Garde la limite de 44 px et ajuste les espaces autour du bouton. Relance les contrôles et mesure le bouton dans les deux thèmes. Indique les vérifications que tu n’as pas pu effectuer.

## Commencer par une démo

Ouvrez **folio/index.html** dans le dossier décompressé. Dans la bibliothèque, empruntez *Orbital Studies*. Retrouvez-le sur votre étagère. Passez en mode sombre, puis rendez-le. Ouvrez ensuite le catalogue de composants pour examiner les états. Les données sont fictives et se réinitialisent au rechargement.

![La bibliothèque Folio en thème clair](images/folio.jpg)

## À donner à votre agent

> Lis AGENTS.md et METHOD.md du dossier Lean Design System. Construis dans un dossier dédié le design system de [produit] pour [public], sur [plateformes]. Couvre [parcours prioritaires]. Utilise [sources de marque et contraintes]. Rédige en français. Déclare tes hypothèses et crée une démo utilisable avec les composants réels. Adapte les vérifications Lean 4 aux données du projet. Montre comment une régression est détectée. Termine par les commandes, les résultats et les limites. Signale les vérifications impossibles.

Pour créer un dossier de travail vide avec les fiches à compléter, lancez depuis la racine du kit la commande suivante.

~~~sh
python3 start.py ../mon-projet
~~~

## Les sept étapes

1. **Intention.** Délimitez les parcours et les risques. Dans Folio, un lecteur peut emprunter et rendre un exemplaire. Un livre prêté à un autre lecteur doit rester indisponible.
2. **Fondations.** Dessinez un écran dense et un état vide. Fixez la hiérarchie, les couleurs, la grille, les espacements, la typographie, les icônes, le focus et le mouvement.
3. **Tokens.** Séparez la valeur du rôle. Dans Folio, le rôle accent pointe vers un bleu cobalt le jour et un bleu clair la nuit. Le bouton conserve le même rôle.
4. **Composants.** Décrivez l’anatomie, l’usage, les paramètres, les états interdits et les interactions clavier. Implémentez chaque famille nécessaire.
5. **Composition.** Assemblez les composants en écrans et parcours. Vérifiez le résultat après annulation, erreur, retour et changement de thème.
6. **Formalisation.** Cherchez une ambiguïté. Un bouton grisé pourrait encore répondre au clavier. Formalisez la règle qui compte ici. Quel que soit le nombre d’activations, un livre indisponible reste indisponible dans le modèle.
7. **Vérification.** Contrôlez les preuves, provoquez une erreur sur une copie, puis observez le produit. Une personne comprend-elle à qui le livre est prêté ? Seul un test avec elle peut répondre à cette dernière question.

## Reproduire les contrôles

Avec Python 3.10+ et Lean 4.19.0 accessibles dans le terminal, lancez les commandes suivantes à la racine du kit.

~~~sh
python3 verification/check.py
python3 verification/test_negative.py
~~~

Le premier contrôle lit folio/system.json, construit un modèle Lean et compare les fichiers générés aux fichiers livrés. Le second essaie huit modifications interdites. Si vous voyez « Rejected » pour chaque variante et que la commande réussit, le contrôle a détecté les erreurs attendues.

Avec Playwright pour Python et Chromium installés, lancez aussi `python3 folio/browser_test.py`.

Pour adapter le kit, commencez par [le mode d’emploi du vérificateur](verification/README.md). Remplacez les transitions d’emprunt et leurs tests par ceux de votre produit. Les neuf propriétés de Folio portent uniquement sur ses données et son modèle.
