# P5-01 · 23 décembre 2026

[Protocole](protocol.md) enregistré en a212f369469b03ce69887d02c7fe6f1939f297af. [Résultats et preuves](../../phase5/README.md). [Inférence](../../phase5/STRUCTURE.md). [Comparaison prospective](../../phase5/TRIAL.md).

## Journal

Le problème initial porte sur l'accord de deux conjonctions positives de taille un ou deux. La réduction par les chemins d'accord donne un problème d'identification. Un arbre alphabétique fournit une borne à une question du comptage pour toute largeur. La récurrence de capacité exclut une profondeur de 2m−1 sur 2^m−1 sites pour tout m≥3. La profondeur optimale y vaut 2m. Une récurrence finie exacte complète ces bornes au prix d'une recherche potentiellement exponentielle. L'exploration plafonnée peut échouer sans conclusion.

La recherche constructive a été étendue progressivement après examen des petits cas. Un agent distinct a construit les arbres par classes de voisinage. La relecture utilise les paires étiquetées et la réponse directe à chaque préparation. La première version énumérait les deux composantes libres. Le calcul par dichotomie de la seconde composante reproduit les empreintes des arbres. [Registre](trees.json) de 2 089 421 feuilles cumulées de profondeur maximale autorisée 0 à 20, avec répétitions entre dimensions. La plus grande instance contient 1 046 181 supports sur 1 446 sites. Une construction par blocs à partir de 1 022 sites étend la plage exacte à 2 044. Les premiers cas non tranchés par cet encadrement sont 2 045 et 2 046. Aucun résultat de priorité bibliographique.

Les premiers essais Lean ont échoué sur des normalisations arithmétiques, des noms de constructeurs et un lemme booléen. La version corrigée passe les contrôles de dépendances dans [Lean 4.30.0](https://github.com/fraware/quantage-research/actions/runs/51372012125). Récurrence adaptative et obstruction infinie avec propext, Classical.choice et Quot.sound. Recherche fixe avec propext. Les constructions supérieures, la réduction des symétries fixes et le passage de la comparaison à l'identification restent hors noyau.

Les deux callbacks Pulser du dépôt sélectionnent le premier caractère. L'inférence identifie le site en tenant compte de la permutation. Les 442 histogrammes sur 33 ordres du premier callback ont concordé avec sa valeur capturée. Un second agent a testé la reconnaissance avant perturbations puis les cas de rejet. Relecture sur MockDevice, sans QPU, sans accès à C23 et sans dépense. Les callbacks sont des fixtures connues. Aucune découverte de défaut inédit déduite. La preuve sur le code suppose son identité avec l'exécutable et des liaisons de noms fiables.

Les [outils et budgets](freeze.json) ont été figés en 6be1f252f8c7625d4aeb9cba483008a2fd91115c. Aucun dossier sous garde externe, participant, temps humain ou résultat de réparation reçu. Comparaison bloquée. Les 24 transitions prévues et les plafonds proposés sont des choix de conception pour le pilote.

## Reproduction

CPython 3.12.16 en local, bibliothèque standard, aucun tirage. Depuis la racine, exécuter les commandes de [reproduction](../../phase5/README.md#reproduce). Comparer les sorties de phase5.twins et phase5.review à trees.json et freeze.json. Le workflow historique refait les comparaisons. Le workflow Lean vérifie les axiomes, la chaîne de mesure puis la correspondance des captures. Les durées de calcul des arbres sont distinctes du coût en questions. Les tests de politique générale couvrent toutes les entrées jusqu'à 50 sites et ceux de la politique par blocs jusqu'à 35 sites. Les arbres aux seuils sont vérifiés séparément sur tous leurs supports.
