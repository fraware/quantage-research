# P6-01 · 23 décembre 2026

[Protocole](protocol.md) enregistré en cd83df43780bba7ba4997a5301e05dfaff5f1d14 sur la base de phase V. Les seuils ont été étendus progressivement en développement. Les preuves analytiques, la séparation résiduelle et les contre-exemples scientifiques sont exploratoires. Les dossiers externes sont absents.

## Capacité

La [récurrence](../../phase6/CAPACITY.md) atteint tous les seuils de profondeur 0 à 30. La largeur maximale à profondeur 30 est 46 339. À profondeur 31 le doublement du témoin de largeur 32 766 atteint 65 532. La profondeur minimale est donc connue à toute largeur de 1 à 65 532. Les deux premières largeurs encore ouvertes dans cet encadrement sont 65 533 et 65 534.

Le [registre](roots.json) donne la profondeur, la largeur, le nombre de feuilles représentées, l'empreinte récursive des décisions et le nombre cumulé d'états accessibles contrôlés. Le plus grand arbre représente 1 073 674 630 supports et les contrôles couvrent 180 253 états distincts au total. Il ne s'agit pas d'un milliard d'expériences. Le [générateur](../../phase6/search.py) essaie des divisions proches de la moitié en fractionnant au plus deux classes. Il ne permet aucune conclusion négative. Le [vérificateur](../../phase6/check.py) repart des morceaux sélectionnés et rejetés, reconstruit les voisinages, élimine les isolés, regroupe les lignes égales et contrôle les deux enfants, leur masse et leur hauteur. Les empreintes fixent les décisions et les descendants. La génération prend quelques minutes sur CPU et dépend des heuristiques. Une première exploration plafonnée à 240 secondes a atteint le niveau 29. La reprise complète jusqu'à 30 a duré environ 288 secondes localement. Un autre agent a recodé le contrôle par voisinages jusqu'à 28 et retrouvé les mêmes empreintes. Les tests comparent aussi le dépliage étiqueté jusqu'à 13.

L'universalité reste ouverte. La preuve écrite donne une formule fermée pour le plafond, une réduction aux seuls résidus frontières et un préfixe de profondeur plancher de 0,52 log₂ N qui respecte les capacités de comptage pour N assez grand. Ce dernier argument utilise le théorème des sous-espaces et ne fixe pas de seuil numérique. Les exemples infinis de résidus non optimaux ne sont pas des contre-exemples aux seuils initiaux.

## Vérification constructive

[Constructive.lean](../../formal/Constructive.lean) vérifie un générateur piloté par une politique, la conservation de l'adjacence par division et regroupement sous hypothèse de lignes jumelles, la correction et le coût du doublement et l'obstruction arithmétique à cinq sites universels. Le générateur retourne un arbre correct en cas de succès. Une politique peut échouer. La suppression des classes vides, les multiplicités, la recherche Python et sa correspondance générale avec Lean restent hors preuve. Le [témoin exporté](../../formal/Witness.lean) est recalculé depuis le générateur Python et réduit dans le noyau sur les 105 supports à 14 sites. Sept questions suffisent et six ne donnent que 64 feuilles. Les premiers contrôles ont signalé un problème de réduction booléenne, un lemme de maximum indisponible et un identifiant réservé. Le contrôle final exige les dépendances constatées, au plus propext et Quot.sound pour les nouvelles déclarations.

## Antériorités et résultats scientifiques

Le problème classique autorise le test de l'étiquette auxiliaire. La [séparation](../../phase6/SEPARATION.md) sur 31 hypothèses donne cinq questions contre six après un transcript réalisable. Deux agents ont trouvé indépendamment le même graphe. [Relecture](separation.json). Le plafond décalé et la compression ont des antériorités. Aucune priorité revendiquée.

Les [trois tutoriels](../../phase6/SCIENCE.md) donnent un coût quadratique pondéré, une corrélation connexe et des produits de Pauli à quatre sites. Sur la révision distincte du [tutoriel AFM](../../phase6/CURRENT.md), la formule spatiale et le code périodique classent en sens inverse deux préparations. [Sorties](science.jsonl) de six cellules épinglées du premier lot et de la fonction du second. Les empreintes couvrent les cellules explicatives pertinentes. Les vérifications concernent les estimateurs, sans optimisation des impulsions ni exécution sur machine quantique. Le [certificat de fidélité](../../phase6/FIDELITY.md) explicite les données supplémentaires requises. Une permutation de rang sur des états mathématiques ne prouve pas une erreur sur les états accessibles à l'expérience.

## Journal, reproduction et garde

CPython 3.12.16 en local, Lean 4.30.0 et QuTiP 5.3.1 dans les workflows. Depuis la racine, sans aléa dans les générateurs, lancer les commandes suivantes. Pour les cellules, utiliser les deux révisions et les chemins du [workflow](../../.github/workflows/history.yml). Pour le témoin Lean, compiler le module Constructive avant Witness comme dans le [contrôle formel](../../.github/workflows/lean-check.yml).

    python -m unittest discover -s phase6
    python -m phase6.check
    python -m phase6.separation
    python -m phase6.export
    python -m phase6.science pulser_v111
    python -m phase6.current after
    python -m phase5.review

Le dernier résultat reste identique au [gel du pilote](../20261223-phase-v/freeze.json). Aucun dossier, verdict de réparation ni journal de temps authentifié reçu. Les simulations et les agents de contrôle ne remplacent pas les personnes sous garde indépendante. Comparaison bloquée. Aucun changement de bras, dépense ou accès à C23.
