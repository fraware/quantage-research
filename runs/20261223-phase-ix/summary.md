# P9-01 · Garanties et choix de l’observable

Le critère de sélection doit dépendre de l’état recherché. Sur le carré amputé d’un coin, le score périodique obtient en moyenne 47,48 % de masse sur les deux damiers contre 46,59 % pour le score spatial signé. La fidélité à leur superposition de phase nulle tombe pourtant de 12,91 % à 7,20 %. Deux amplitudes de phase relative opposée peuvent donner les mêmes probabilités que deux amplitudes en phase. Les trois scores de sélection ignorent cette différence.

## Expérience appariée

[Protocole](protocol.md) enregistré à 66bf1397, choix gelés à 423091d2 avant le calcul des amplitudes natives. Positions, ordre des sites, gains et bruits figurent dans [le code](../../phase9/campaign.py). Les deux conventions spatiales regroupent les déplacements signés non nuls ou ceux dont les deux composantes sont strictement positives. La troisième utilise les décalages cycliques de −4 à 4 inclus, avec leur multiplicité. L’ordre alterne les deux couleurs. Les changements de géométrie comprennent le choix d’ordre associé. Le cycle à huit sites diffère de la phase VIII à douze sites.

Pour chacune des neuf cellules et des huit graines, trois recherches bayésiennes et un flux uniforme commun. Même plan de 30 points, mêmes nombres aléatoires de tirage, mêmes ensembles de 768 propositions par itération adaptative. Amélioration espérée sur processus gaussien de Matérn 5/2, longueur 0,4 sur le cube unité, écart type du bruit fixé à 0,1 après standardisation. Le contrôle uniforme conserve son propre gagnant par score. Les 34 560 évaluations de mille tirs incluent les répétitions communes. Le calcul local initial a pris environ 187 secondes, hors simulation native et analyses. Aucun coût QPU.

La recherche utilise une décomposition symétrique en 250 pas avec polynôme d’ordre sept pour le terme transverse. Le canal de lecture indépendant agit sur la distribution avant tirage. Le gain réduit affecte la dynamique et la validation. Le [rejeu natif](../../phase9/native.py) vérifie les bornes, la durée de 1 µs et les probabilités par chaîne de bits sur le simulateur Pulser 1.9.0 avec QuTiP 5.3.1. Sur 432 sélections, 226 impulsions distinctes par géométrie et commande effective au total. L’écart maximal en variation totale aux points retenus vaut 0,00739 au plus. Cela ne borne ni les erreurs de phase ni les changements de trajectoire pendant la recherche.

| Recherche | Masse des damiers ↑ | Fidélité cohérente ↑ | Liaisons en défaut ↓ |
|---|---:|---:|---:|
| Signée | 59,41 % | 43,60 % | 15,84 % |
| Positive | 55,92 % | 39,88 % | 18,90 % |
| Périodique | 60,66 % | 41,64 % | 14,93 % |
| Uniforme, sélection signée | 38,21 % | 26,99 % | 26,63 % |
| Uniforme, sélection positive | 36,53 % | 25,51 % | 27,40 % |
| Uniforme, sélection périodique | 40,18 % | 28,40 % | 25,29 % |

[Analyse complète](analysis.json). Moyenne périodique moins signée en points de pourcentage avec intervalles descriptifs à 95 % par rééchantillonnage des huit graines entières, 50 000 réplications, graine 9188. Masse +1,25 [−1,28, +3,71], fidélité −1,96 [−5,06, +0,90], défauts −0,90 [−2,19, +0,33]. Les trois intervalles incluent zéro. L’interaction de fidélité entre carré amputé et rectangle vaut −7,86 [−13,46, −3,05]. Sur le rectangle, une réflexion échange les couleurs et préserve le Hamiltonien global et l’état initial. Les amplitudes des damiers coïncident et les deux premiers critères aussi. Sur le périmètre, la rotation d’un quart de tour conserve les couleurs. L’égalité n’y est pas garantie. Huit graines, comparaisons multiples sans ajustement, bruits hypothétiques et géométries fixes limitent toute généralisation. La fidélité utilise l’état complexe simulé et demanderait une mesure supplémentaire en laboratoire.

## Diagnostic exploratoire de phase

Après lecture des résultats, nous décomposons exactement la fidélité pour les états purs simulés. Pour les deux amplitudes a et b, elle vaut la masse moins (|a|−|b|)²/2 et moins |a||b|−Re(a* b), où l’étoile désigne la conjugaison. Sur le carré amputé, la différence périodique moins signée se décompose en +0,89 point de masse, +0,29 point grâce à un meilleur équilibre et −6,89 points liés à la phase, soit −5,71 points. Cette identité explique l’écart observé sans identifier sa cause dynamique. [Données par graine](coherence.json).

Le [calcul de parité](../../phase9/coherence.py) applique virtuellement X sur les sites à un du mot 01010101. Les damiers deviennent les deux mots constants. Pour k de 0 à 7, prendre θ=kπ/8 et calculer la parité dans la base de cos(θ)X+sin(θ)Y sur les huit sites. Le produit envoie chaque mot de poids w sur son complément avec phase exp(i(8−2w)θ). La somme pondérée par (−1)^k annule tous les termes de poids 1 à 7 par sommation géométrique. Diviser cette somme par 16 donne Re(a* b). Les 432 reconstructions coïncident à 10⁻¹² près avec les calculs directs, y compris en présence d’amplitudes hors des damiers. Cette opération idéale exige de distinguer les sous-réseaux. Sa réalisation sur le matériel considéré et son coût statistique restent à établir. Aucune mesure supplémentaire n’a été effectuée en laboratoire.

## Arbres et extraction

Lean 4.30.0 vérifie [la construction](../../formal/Rectangle.lean), [la borne réciproque](../../formal/RectangleCount.lean) et [la classification à six](../../formal/SixSite.lean). Les sorties de dépendances indiquent uniquement extensionnalité propositionnelle, choix classique et Quot.sound. Le [théorème classique](../../phase9/RECTANGLE.md) lève la prémisse externe de la réserve 3h. La [nouvelle preuve](../../phase9/FRONTIER.md) réduit cette réserve à h−7 pour h≥32, avec calcul entier sur grille et contrôle de l’erreur entre les points. Elle établit aussi une obstruction aux deux seules coupes utilisées pour une réserve constante uniforme sur les résidus. La [classification à sept](../../phase9/SEVEN.md) révèle une obstruction récursive. Ces deux derniers résultats restent hors Lean. Égalité universelle et marge constante pour les registres complets restent ouvertes.

[Extraction](../../phase9/SEMANTIC.md). Le compilateur figé à 286484e compare supports d’indices, réductions et facteurs. Une comparaison d’extrémum sur cinq, quatre abstentions. Il retrouve la paire manquante et le facteur dix déjà connus dans MWIS. Le noyau QUBO concorde sur dix paires. L’analyse postérieure de la médiane distingue 25 entrées de 20 entrées positives, sans établir l’intention. Le corpus public apparenté ne mesure pas la généralisation indépendante.

## Reproduction

Base, graines et conditions dans le protocole. Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 pour la recherche. [Versions natives](packages.txt). Le workflow [phase9.yml](../../.github/workflows/phase9.yml) fixe Pulser au commit 03458f54d67d189f8f06217510838ad9c171d981 pour les notebooks sous after/tutorials. Depuis la racine, dans un environnement avec les dépendances correspondantes, utiliser deux répertoires distincts pour les preuves gelées et le nouveau calcul.

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    python scripts/check.py
    python -m unittest discover -s phase9
    python -m phase9.frontier
    python -m phase9.audit --full
    mkdir -p evidence
    python -m phase9.native after evidence
    python -m phase9.audit --path evidence
    python -m phase9.coherence --path evidence
    python -m phase9.test_semantic after

Le rejeu local intégral retrouve toutes les propositions à l’identique et les scores à 10⁻¹² près. Les versions numériques peuvent changer les quasi-égalités. L’audit recalcule les trois critères par chaînes de bits et vecteur cible. Les fichiers NPZ contiennent les propositions, les scores et les amplitudes, sans les tirs individuels. La revue interne ne remplace pas une évaluation indépendante. C23 reste réservé.
