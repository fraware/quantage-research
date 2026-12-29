# Phase XII · Que distingue réellement la mesure ?

[Protocole](protocol.md) enregistré à 96c718c1 sur la base 238c8267. [Méthode](../../phase12/readout.py) gelée à fe2b757a avant la collecte. Sélection et évaluation internes, aucune garde externe. Aucun envoi de travail à un QPU.

## Diagnostic autonome

[Onze circuits](../../phase12/SOURCES.md) d’une même suite QASMBench, sept analyses de bout en bout du texte OpenQASM aux probabilités conditionnelles sur le canal injecté, quatre abstentions. Six expériences sensibles en Z. Une expérience insensible en Z devient discriminante en mesurant X sur un seul site, avec un écart de probabilité de 1/40. Le [cas Q01](../../phase12/READOUT.md) produit des nombres aléatoires. L’uniformité observée est intentionnelle. Il s’agit d’un diagnostic de calibration, aucune erreur scientifique historique démontrée. La source ne définit pas les taux de bruit de ce test.

La propagation exacte des stabilisateurs, le calcul matriciel indépendant et la lecture native par Qiskit Aer contrôlent les sept cas. Les [résultats](verification.json) incluent 160 contrôles pseudo-aléatoires, graine 271226, et six diffusions GHZ. Dans le modèle injecté, le critère de phase XI sur les sites actifs suffit déjà à décider si la loi change. La valeur ajoutée porte sur la quantification exacte, le choix du témoin et la prise en charge du bruit localisé. Sur les contrôles GHZ, une seule porte bruitée suffit pour rendre nécessaire le changement des n axes. Aucun taux de succès général ni avantage sur expert établi.

## Mesure continue

La [preuve de raccordement](../../phase12/MEMORY.md) tient compte des queues de convolution et de l’influence des commandes futures sur l’état de préparation. L’état de référence se situe après l’attente dans la séquence de même longueur avec suffixe nul. Biais maximal garanti sous rampe de gain de ±1 % et phase tirée indépendamment à chaque tir, 0,017941 avec 208 ns de garde additionnelle, 0,013661053 avec 320 ns. Le calcul à 204 ns est non concluant. La limite de 6000 ns réserve respectivement 940 et 828 ns aux commandes de préparation.

[Évolution directe](continuous.json) depuis le fondamental sur 27 séquences à huit sites. Le plus grand biais moyen absolu des trois configurations atteint 0,00014524. La fidélité de référence ne dépasse pas 0,01217 sur ces exemples, conçus pour éprouver le contrôle. Ce résultat porte sur la lecture. Il ne prouve ni préparation utile ni validité des anciens budgets de tirs. Absence de dissipation dans le modèle, aucune calibration physique. Les deux volets expérimental numérique et analogique étudient des dispositifs distincts.

## Mathématiques

[Argument adaptatif](../../phase12/ADAPTIVE.md). Soient K=n+1, c=1/(K sin(π/(2K))) et r le minimum strictement positif des rayons des paires complémentaires. À populations connues et erreur déterministe ε en variation totale par base, le risque minimax de la fidélité optimisée en phase vaut 2cε à une erreur O(ε³/r²) près pour n fixé. Pour n impair au moins trois, égalité exacte à ε/r suffisamment petit, seuil existentiel. La preuve retarde le choix d’un état central jusqu’à la fixation de la dernière mesure. [96 diagnostics](../../phase12/adaptive_check.json) sur deux et trois sites, graine 1287. Preuves écrites, aucune nouvelle formalisation Lean ni priorité historique revendiquée.

## Rejeu

Python 3.12.16, NumPy 2.3.5 et SciPy 1.17.0 en local. Deux environnements CI distincts pour Pulser 1.9.0 avec QuTiP 5.3.1 et Qiskit 2.2.3 avec Aer 0.17.2. [Workflow commun XI–XII](../../.github/workflows/phase11.yml). Les comparaisons matricielles utilisent des tolérances, les bornes de mémoire et les rapports de contraste sont rationnels. Exécuter depuis la racine, assertions Python activées.

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    python scripts/check.py
    sha256sum -c runs/20261227-phase-xii/*.sha256
    python -m phase12.verify | diff - runs/20261227-phase-xii/verification.json
    python -m phase12.native
    python -m phase12.adaptive_check
    python -m phase12.memory | diff - phase12/memory.json
    python -m phase12.memory --probe
    python -m phase12.memory --native
    python -m phase12.continuous

Suite prioritaire, extraire le modèle de bruit réellement exécuté et le contrat scientifique de chaînes inédites sous garde externe, puis optimiser la préparation avec la mémoire et la dissipation. C23 réservé.
