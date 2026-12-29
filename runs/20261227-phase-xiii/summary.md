# P13-01 · De la question expérimentale à une mesure discriminante

[Protocole](protocol.md) enregistré le 27 décembre 2026 à a079f189 sur la base 7271d055. L’article étudie les pertes de sens lors du passage de la question scientifique au programme. Deux dispositifs distincts, circuits Qiskit et modèle analogique à huit sites. Le second ne constitue pas une réparation matérielle des premiers.

## Découverte scientifique

**Critère principal, zéro contradiction scientifique autonome confirmée sur huit dépôts.** [Méthode](../../phase13/extract.py) gelée à d5a16c7d avant sélection et [sorties](predictions.json) scellées à c77bde41. Un seul diagnostic conditionnel. Sur A07, probabilité de désaccord de 0,005 vérifiée avant et après compilation contre 0,05 avec les taux injectés de phase XII. Sept abstentions. La [revue](../../phase13/REVIEW.md) et les [reconstructions](reconstruction.json) identifient les écarts suivants après gel.

* A02 associe un canal à un site à CX. Aer 0.17.2 refuse cet appel.
* A03 annonce une corrélation d pour la paire Φ+ alors que le circuit produit (1+3d)/4. Pour d=1/2, la simulation donne 0,625. Vingt comparaisons sur quatre variantes de Bell.
* A08 ajuste une dynamique sur douze temps absents des commandes et du bruit. Les observations sont des tirages équiprobables sous le modèle étudié. Le résultat conservé dans le notebook contient deux décisions de sens différent. Sa provenance d’exécution reste inconnue.

La [reconstruction statistique](notebook_null.json) reproduit la règle fondée sur la valeur absolue de κ. Sur 1 000 répétitions sans dépendance au temps, elle signale une dérive 956 fois. Quinze échecs de convergence, 29 résultats silencieux. Dans 888 cas signalés, aucun des deux critères d’information ne favorise l’extension. Les deux environnements ont utilisé les mêmes tirages. Le [contrôle](contrast.json) introduit un canal variable et une mesure X ou XX. Ni le canal seul ni la base seule ne transmettent une décroissance moyenne dans ces exemples. L’intervention complète restitue exp(−t) après normalisation. Elle ne démontre aucun mécanisme nouveau.

Après révision, le [second gel](../../phase13/TRANSFER.md) à bd81baf4 repère rétrospectivement A02 et les deux boucles de A08. Sur huit autres dépôts, 23 inscriptions de portes et cinq boucles examinées sur six sources, deux sans couverture. Aucune alerte. La [revue secondaire](../../phase13/SECOND_REVIEW.md) ne trouve aucun cas positif dans ces deux catégories. Sensibilité inconnue. Aucun essai sous garde externe, aucune comparaison à un expert. Détails et bornes dans [le rapport](../../phase13/DISCOVERY.md).

## Préparation et lecture continues

[Protocole physique](../../phase13/PREP.md) à huit sites, 47 commandes de 20 ns, garde supplémentaire de 208 ns, lecture de 4852 ns. Durée totale 6000 ns. Les 18 départs utilisent 7515 évaluations de l’objectif approché. La référence est l’état à 1148 ns calculé à longueur constante avec suffixe nul. Le cas de contrainte de phase XII atteignait 0,0121651. Il ne s’agissait pas d’une optimisation concurrente.

| Grandeur | Résultat dans le modèle |
|---|---:|
| Recouvrement carré nominal | [0,922404514111, 0,922404514334] |
| Borne inférieure sous gain de préparation constant à ±1 % | 0,920144266754 |
| Borne inférieure sous gain de préparation mesurable à ±1 % | 0,649185947608 |
| Probabilité moyenne garantie dans ce dernier cas avec lecture sous rampe | 0,631245755097 |
| Moyenne numérique nominale Pulser et QuTiP | 0,921732690332 |

La première intégration DOP853 sortait de l’intervalle de 1,31×10⁻¹⁰. Le calcul à tolérance resserrée donne 0,922404514218. Sur neuf phases, l’[émulation](optimized.json) diffère de l’autre solveur d’au plus 2,90×10⁻⁶ pour chaque probabilité. La [preuve numérique](../../phase13/prep_cert.json) dépend du modèle unitaire et de l’argument écrit sur les résidus. Aucune certification Lean des équations physiques.

[Plan de test](../../phase13/prep_witness.json) conditionnel à 1200 tirs, taux hypothétiques γ=κ=0,00025 par µs, erreurs de détection indépendantes calibrées à 1 % et 5 %, phase fraîche uniforme indépendante à chaque tir. Rejeter l’hypothèse biseparable à chaque tir pour un score corrigé moyen d’au moins 0,573. Chaque probabilité d’erreur est inférieure à 5 % pour les hypothèses séparées étudiées. Le biais de lecture autorisé passe à 0,032497 avec dissipation. Aucun tir, aucune QPU, aucun coût externe.

## Théorie et formalisation

La [preuve écrite](../../phase13/THEORY.md) étend aux tailles paires l’égalité locale du risque minimax adaptatif déterministe avec le balayage régulier. Pour n fixé, K=n+1 bases produits supplémentaires, populations connues strictement positives, r minimum des rayons complémentaires et 2ε/r assez petit, le risque vaut 2ε/[K sin(π/(2K))]. La preuve compare deux réponses à l’avant-dernière requête. [Réduction au jeu scalaire](../../phase13/GAME.md), seuil universel algébrique calculable en principe, [borne explicite prudente pour n impair](../../phase13/ODD.md). Aucun seuil numérique optimal ni priorité historique établie. [Contrôles](../../phase13/theory.json) sur 69 632 valeurs scalaires, 528 modes et 144 menus.

[Lean](../../formal/Intervention.lean) vérifie la séparation par un terme autorisé dans un catalogue à coefficients entiers, la minimalité sous témoin et borne inférieure, les réponses compatibles sur un chemin commun et l’obstruction d’estimation pour deux états suffisamment séparés. Les hypothèses de cette réduction et les parties analytiques demandent encore une preuve de correspondance.

## Rejeu et suites

Depuis la racine, consulter le [workflow commun](../../.github/workflows/phase11.yml), les [versions du notebook](packages.txt) et les commandes de [préparation](../../phase13/PREP.md). Python 3.12.16, NumPy 2.3.5 et SciPy 1.17.0 en local. Les jobs Aer, notebook et Pulser utilisent des environnements distincts. Aucune importation du code des candidats. Ne pas désactiver les assertions Python.

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    python scripts/check.py
    sha256sum -c runs/20261227-phase-xiii/*.sha256
    python -m phase13.extract phase13/examples.json
    python -m phase13.questions phase13/second.json
    python -m phase13.aer
    python -m phase13.null
    python -m phase13.contrast
    python -m phase13.audit
    python -m phase13.native
    python -m phase13.theory
    lean formal/Intervention.lean

Prochaine cible, une découverte autonome sous garde externe à partir de la chaîne d’appels, du contrat et de l’observation effective. Le pilote de phase V attend toujours un dépositaire indépendant. Sur le registre analogique, obtenir les paramètres de calibration, vérifier la disposition et modéliser les erreurs corrélées avant toute extrapolation. C23 réservé.
