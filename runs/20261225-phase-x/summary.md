# P10-01 · De la formule à la mesure physique

[Protocole](protocol.md) enregistré à 868e6e2a. [Découverte](../../phase10/DISCOVERY.md) · [Identifiabilité](../../phase10/IDENTIFY.md) · [Seuils](../../phase10/THRESHOLD.md) · [Lecture robuste](../../phase10/ROBUST.md) · [Comparaison bibliographique](../../phase10/PRIOR.md).

## Découverte scientifique

Trois séries de neuf, neuf et sept extraits publics. Les indices lexicaux apparaissent sur six, sept et six extraits. Première série, quatre pistes structurelles et neuf abstentions sur la validité scientifique. Deuxième série, aucune expression arithmétique retrouvée après adaptation à la première. Troisième série, le nouvel interprète retrouve la fraction paire et la parité signée sur F01, la masse des extrémités sur F04. Vingt sondes par expression. Les versions et prédictions sont enregistrées avant la lecture des appréciations. Le choix des extraits et la revue partagent le même environnement. Les taux de détection et la supériorité sur expert sont inconnus.

Trois diagnostics après ouverture des références. Le produit d’un état de Bell et d’un qubit plus atteint 0,75 pour la borne X08 et 0,548662 pour X09 à huit angles, contre une fidélité de 0,5. Ce contre-exemple porte sur le domaine de tous les états. Il ne démontre aucune erreur dans un résultat expérimental archivé. Le balayage F05 divise deux histogrammes par 1 024 malgré un total idéal réglable. Sous les totaux demandés, le score par défaut est doublé. Le calcul principal est correctement normalisé. Les [sondes](probes.json) et le [contrôle des appels](normalization.json) suivent la revue.

## Résultats analytiques

Le seuil biséparable exact de X09 à trois sites et huit angles vaut environ 0,658691. Son maximum sur toutes les tailles et tous les nombres d’angles K≥3 vaut 1/2+1/(2√3), atteint à huit sites et trois angles. La preuve explicite l’état saturant et rapproche le calcul du critère de Han et Kye. Le balayage complet répare le biais de population. La variance de l’estimateur et la décision sur des tirages demandent un traitement séparé.

À populations fixées, le diamètre des cohérences complémentaires réelles repose sur un programme linéaire et des états extrêmes positifs. Pour deux partitions, une coupure minimale détermine le diamètre d’une paire. Exemple à trois sites, deux diamètres 1/4 deviennent zéro après combinaison. [Contrôles](diameter.json) sur 180 comparaisons d’optimisation et 360 rotations, écart maximal des distributions inférieur à 3×10⁻¹⁷. La preuve de n+1 bases pour une fidélité de phase nulle autorise des axes locaux différents, sous mesures projectives produits. Aucun transfert aux lectures avec interactions. [Lean](../../formal/Identifiability.lean) vérifie l’arithmétique entière d’une classe, les extrêmes, l’agrégation, la fuite et la décision. Les résultats matriciels, combinatoires généraux et dynamiques sont établis séparément. Antériorité non établie.

## Réplication et décision

Choix gelés à 90222c2f. Trois géométries, douze graines, lecture idéale ou erreurs indépendantes 1 % et 5 %, gain unitaire ou 0,96. Trois optimisations bayésiennes et un flux uniforme commun, 30 départs sur 120 appels, mille tirs chacun. Total de 69 120 évaluations et 69,12 millions de tirs simulés. Le rejeu complet local de 388 secondes retrouve les propositions et les scores à 10⁻¹² près. Sur 864 choix, 427 commandes distinctes en comptant les géométries. Validation native Pulser 1.9.0, QuTiP 5.3.1 sur les choix. Les trajectoires de recherche utilisent un simulateur approché.

| Sélection | Masse ↑ | Fidélité de phase nulle ↑ | Défauts ↓ |
|---|---:|---:|---:|
| Signée | 60,06 % | 43,27 % | 16,70 % |
| Périodique | 60,50 % | 44,11 % | 15,69 % |
| Masse | 73,00 % | 48,58 % | 10,05 % |
| Uniforme, choix signé | 43,39 % | 28,93 % | 23,12 % |
| Uniforme, choix périodique | 43,47 % | 29,04 % | 22,46 % |
| Uniforme, choix par masse | 51,61 % | 33,05 % | 20,57 % |

Sur le carré amputé, périodique moins signé vaut −0,297 point de fidélité, sept graines négatives sur douze. Les moyennes après omission successive vont de −1,303 à +1,058 point. Interaction avec le rectangle −0,938 point, six graines négatives. Ces étendues ne sont pas des intervalles de confiance. Sur les trois conditions communes à la phase IX, −0,634 point contre −5,71 auparavant. Les observations ne reproduisent pas une perte stable. Sur la moyenne des géométries et conditions par graine, la masse directe améliore la masse et réduit les défauts face aux deux scores sur les douze graines. La cohérence est un objectif distinct.

Pour chaque sélection du contraste primaire, 500 tirs Z et 100 à chacun des cinq angles idéaux. Si M est la masse cible, L celle des autres mots de poids quatre et Q la parité moyenne, la fidélité est comprise entre (M+Q±L)/2. Le contraste utilise la borne haute du périodique et la borne basse du signé. Les amplitudes des variables par tir Z sont 1/2 et 1, celles des deux séries de parité valent 1 après mise à l’échelle. D’où la somme des carrés 3,25/(500×48). Sur 96 000 tirs supplémentaires, estimation +0,8125 point et rayon unilatéral de Hoeffding à 95 % de 1,4242 point. Borne supérieure +2,2367 points. Abstention, conditionnellement à ces sélections et aux axes idéaux. Voir les [résultats par graine et les comptages](analysis.json).

## Lecture avec interaction

Sur 16 choix antérieurs, la [rotation naïve](../../phase10/DEVICE.md) échoue 16 fois avec l’intervalle resserré et 15 fois avec la borne linéaire. L’erreur maximale de parité avoisine 0,936. La [première réparation](../../phase10/REPAIR_DEVICE.md) vise le gain nominal. La seconde utilise neuf phases, 352 ns d’attente et 54 segments de 80 ns. Seule la fréquence du mot nul est exploitée. À entrée identique et gain constant inconnu de 0,99 à 1,01, le [certificat rationnel](robust.json) borne l’erreur systématique absolue par 0,011581 pour tout état de cette géométrie. Contrôles distincts par exponentielles matricielles à 17 gains et par [émulation native](robust_native.json) sur deux entrées au gain nominal. Hors Lean. Aucun essai matériel. Filtrage, erreurs de détection, dérive et calibration supplémentaire sortent du modèle. La réparation exploratoire ne modifie pas la décision primaire.

## Arbres et reproduction

| Profondeur | Largeur atteinte | États visités |
|---|---:|---:|
| 31 | 65 534 | 133 905 |
| 32 | 92 680 | 137 757 |
| 33 | 131 070 | 149 754 |

Le doublement à partir de 32 étend la plage exacte à 185 360 sites. La recherche à 34 a expiré après 800 secondes. Les cas 185 361 et 185 362 restent ouverts ici. Les vérifications Python reprennent les politiques précédentes jusqu’à 30, les rectangles et les règles de petits résidus des phases antérieures. Aucun certificat Lean complet des arbres. Ni égalité universelle ni écart constant démontré.

Depuis la racine, avec [ces versions](packages.txt), le tutoriel Pulser fixé dans le [workflow](../../.github/workflows/phase10.yml) et les archives conservées dans ce dossier, exécuter

    python -m unittest discover -s phase10
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m phase10.analysis --full
    python -m phase10.recheck runs/20261225-phase-x/b*.gz
    python -m phase10.robust --workers 2
    lean formal/Identifiability.lean

Le protocole humain de phase V attend toujours une garde indépendante. Aucun participant ni résultat attribué à un expert. C23 réservé. Priorité suivante, éprouver les erreurs de forme d’onde et de lecture et tester le diagnostic autonome sur des appels complets sous garde indépendante.

## Complément exploratoire

Sous un gain de lecture commun aux 96 entrées, la [comparaison appariée](../../phase10/ROBUST.md) limite le biais du contraste à 0,001033775 sur les amplitudes archivées normalisées. La différence attendue reste négative. La correction d’un détecteur indépendant et exactement calibré conduit à un budget suffisant de 2 130 624 tirs pour limiter à 5 % le risque d’inversion du signe sous ces hypothèses. Ces tirs sont un calcul de dimensionnement. La décision préenregistrée reste une abstention.
