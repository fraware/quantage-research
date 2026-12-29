# P8-01 · Choix de l'observable, optimisation et profondeur adaptative

La phase VII a établi deux inversions locales. Cette expérience suit la décision jusqu'à l'état sélectionné. Elle évalue séparément la généralisation à de nouvelles sources. Les résultats mathématiques portent sur le coût de l'identification adaptative d'un support.

## Recherche appariée

[Protocole](protocol.md) gelé au commit fa291936 avant la recherche. [Gagnants](winners.json) gelés au commit 854c2742 avant [évaluation native](https://github.com/fraware/quantage-research/actions/runs/51442761646/job/158964120892). Les trois objectifs sont classés dans toutes les matrices par déplacements signés, déplacements strictement positifs, puis code périodique. L'axe méthode donne la recherche bayésienne puis la référence uniforme.

| Objectif maximisé | Probabilité moyenne des damiers | Médiane | Référence uniforme | Excitations moyennes |
|---|---:|---:|---:|---:|
| Signé | 48,66 % | 51,11 % | 25,12 % | 5,27 |
| Positif | 35,57 % | 37,27 % | 23,62 % | 4,87 |
| Périodique | 54,37 % | 52,95 % | 27,65 % | 5,43 |

Chaque ligne résume douze blocs de 120 évaluations. La référence sélectionne séparément pour chaque objectif dans le même ensemble de 120 impulsions uniformes par bloc. La probabilité des motifs 010101010101 et 101010101010 mesure le succès en base de calcul. Elle ignore la phase relative. Les trois critères peuvent sélectionner des distributions différentes même si leurs probabilités des damiers sont proches.

| Comparaison bayésienne | Écart moyen en points | Intervalle descriptif à 95 % | Victoires / égalités / défaites | Variation totale moyenne |
|---|---:|---:|---:|---:|
| Périodique moins signé | +5,71 | +0,27 à +11,51 | 9 / 0 / 3 | 0,256 |
| Périodique moins positif | +18,80 | +9,88 à +28,28 | 10 / 1 / 1 | 0,374 |
| Positif moins signé | −13,09 | −24,50 à −2,32 | 4 / 0 / 8 | 0,391 |

Intervalles percentiles sur 50 000 rééchantillonnages de blocs entiers, graine 8233. Aucun ajustement pour comparaisons multiples. Pour nuancer la première comparaison, un test des signes bilatéral exploratoire sur 9 victoires sur 12 donne p = 0,146. Il mesure la fréquence des victoires et non la différence de moyennes. L'avantage moyen de la fonction du notebook est une observation sur ce protocole. Ce résultat ne tranche pas le choix de la définition physique ni la supériorité générale d'un objectif.

### Méthode et coûts

- [Tutoriel Pulser 1.9.0](https://pulser.readthedocs.io/en/v1.9.0/tutorials/optimization.html), registre et bornes de la phase VII. Douze graines de 8200 à 8211. Trente points uniformes puis 90 choix par amélioration espérée sur 768 candidats uniformes frais par tour. Noyau Matérn 5/2, longueur 0,4 sur le cube unité, variance de régularisation 0,01 sur scores standardisés. Les facteurs de référence positifs 48, 9 et 13 ne changent pas la sélection après standardisation. Implémentation propre, distincte de gp_minimize.
- Même tirage de candidats et mêmes uniformes pour l'inversion des fonctions de répartition dans un bloc. Chaque proposition est choisie avec la seule colonne de son objectif. Les 4 320 appels bayésiens et les 1 440 appels uniformes partagés font 5,76 millions de tirs simulés, avec répétitions des mêmes points initiaux. Modèle cohérent approché à 250 pas. Recherche locale en 80,4 s, CPython 3.12.16, NumPy 2.3.5, SciPy 1.17.0, BLAS à un fil. Cette mesure de temps ne comprend pas les relectures.
- 72 sélections, 52 vecteurs distincts. Vérification sans bruit de tir par QutipBackendV2 sur AnalogDevice simulé avec le constructeur du notebook épinglé. [Versions natives](packages.txt). La réévaluation native des gagnants ne corrige pas un éventuel biais du modèle approché dans la trajectoire de recherche. Aucun accès matériel ni pilote sous garde indépendante.
- [Trajectoires](trace.npz) avec x de dimensions 12 × 4 × 120 × 6 en coordonnées unitaires et y de dimensions 12 × 4 × 120 × 3. Le quatrième bras contient la référence commune. [Distributions natives](states.npz) dans l'ordre des gagnants, colonnes binaires de 0 à 4095. [Mesures croisées](results.json) et [analyse](analysis.json). La relecture complète change le regroupement des appels au simulateur et recalcule chaque acquisition et score. Un calcul indépendant des covariances et des motifs vérifie les sorties natives.

## Transfert sans consultation des corrections

Les [quatre sources et la grammaire](../../phase8/preselection.md) ont été gelées au commit 9076a3d. Sur [111 fragments](blind.json), une piste et zéro comparaison complète. Aucun résultat de précision sans étiquettes. Le [suivi exploratoire](../../phase8/BLIND.md) du problème d'ensemble indépendant pondéré retrouve deux paires non adjacentes, dont une seule est visitée. La seconde différence est un facteur dix explicite. Sur la [géométrie du notebook](mwis-native.json), le maximum est bien la paire visitée, de sorte que l'omission n'y modifie pas le maximum. Le code donne 0,769275 contre 0,0769275 pour la lecture littérale. Les [contre-exemples synthétiques](mwis.json) isolent l'effet potentiel de l'omission. Une intention heuristique pour le facteur dix reste possible. L'analyse détaillée a été élaborée après la récupération de la piste.

## Combinatoire et preuve

La [construction](../../phase8/GROWTH.md) ferme R(a,b) à profondeur h dès que T(a)+ab+3ah ≤ 2^h. Elle limite à 3h la perte de largeur vis-à-vis du comptage et classe exactement R(6,b). Les exclusions ont lieu pour b = (4^j−22)/6 dès j = 3. Contrôles de 233 902 étapes ou feuilles et des profondeurs 5 à 4096 pour la règle à six. La frontière universelle reste ouverte. Voir [périmètre formel](../../phase8/FORMAL.md).

## Reproduction

Depuis la racine, conserver les versions locales pour la relecture intégrale. Le [workflow](../../.github/workflows/phase8.yml) récupère Pulser au commit 03458f54d67d189f8f06217510838ad9c171d981 sous after et configure le simulateur. La commande campaign écrit trace.npz dans le répertoire courant. Le contrôle intégral lit les données archivées dans le dossier du cycle.

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    python -m phase8.audit --full
    python -m phase8.campaign > winners.json
    python -m unittest discover -s phase8
    python -m phase8.growth
    mkdir -p evidence
    python -m phase8.native after evidence
    python -m phase8.audit --path evidence
    python -m phase8.blind after
    python -m phase8.mwis after --native
