# Contre-exemples pour réviser des formulations d'optimisation binaires

## Résumé

Un modèle de langage peut produire une formulation qui respecte le format demandé tout en décrivant un autre problème. Nous étudions une procédure de révision qui lui fournit des contre-exemples exacts pour corriger ce type d'erreur. Sur vingt problèmes synthétiques de sélection binaire, nous comparons, à partir de la même proposition initiale, une révision guidée par un vérificateur et une auto-révision générique. La fidélité exige l'accord avec une référence annotée sur les décisions faisables et sur les valeurs de l'objectif. Sur 20 cas, la révision guidée donne 13 formulations fidèles contre 12 pour l'auto-révision. Le gain de 1 cas reste en deçà du seuil fixé à 4. La génération directe à deux candidats en donne 15. Lors de la révision guidée, le modèle a ajouté une contrainte manquante et rendu infidèle une autre proposition, initialement correcte. Ce résultat porte sur un modèle et un corpus de convenance.

## Introduction

Pour résoudre une demande de sélection, il faut d'abord traduire ses règles en contraintes. Un solveur peut ensuite trouver la meilleure solution du modèle qu'il reçoit. Si, par exemple, une taille minimale de sélection a été omise, la meilleure solution de ce modèle peut violer la demande. L'évaluation doit donc porter sur la formulation elle-même.

Des systèmes tels qu'OptiMUS construisent et révisent des modèles d'optimisation à partir de descriptions textuelles [1]. La synthèse de programmes guidée par contre-exemples fournit un précédent pour la boucle proposition, vérification et révision [2]. Dans notre étude, un vérificateur déterministe produit les contre-exemples, puis un modèle de langage propose une révision complète. La procédure de génération stochastique peut ignorer le témoin ou altérer d'autres parties du modèle.

Nous posons une question précise. **À budget d'appels comparable, une révision guidée par un vérificateur produit-elle des formulations plus fidèles qu'une consigne de relecture générique ?** Le test porte sur de petites combinaisons de contraintes absentes du développement. Leur taille permet de vérifier chaque décision possible. Le cas d'une contrainte corrigée et celui d'une régression décrivent ce que ce retour a permis et ce qu'il a laissé subsister.

## Méthodes

### Problèmes et référence

Chaque demande associe un texte en français ou en anglais à des données structurées. Il faut choisir des éléments de poids $w_i$ et de coût $c_i$. La variable $x_i$ vaut 1 quand l'élément $i$ est retenu. La référence maximise
$$
f(x)=\sum_{i=0}^{n-1} w_i x_i,\qquad x\in\{0,1\}^n.
$$

Les exclusions d'éléments par paires figurent dans chaque problème. Le texte peut ajouter un budget, des bornes sur le nombre d'éléments, des éléments obligatoires ou interdits et des implications entre choix. Les contraintes effectivement demandées définissent l'ensemble faisable $D$. Une demande contradictoire a pour référence l'ensemble vide.

Le modèle de langage produit les variables, les coefficients de l'objectif et toutes les contraintes du candidat. Une grammaire fixe la famille de modèles et le sens de maximisation. Un compilateur traduit les expressions linéaires en coefficients entiers en respectant les coefficients et les indices écrits. Une clause absente du candidat reste absente du modèle compilé.

### Fidélité sur une instance

Nous notons $\widehat D$ et $\widehat f$ l'ensemble faisable et l'objectif du candidat. Une formulation est **fidèle** si les deux égalités suivantes sont satisfaites pour toute décision binaire.
$$
\forall x\in\{0,1\}^n,\qquad
[x\in\widehat D]=[x\in D],\qquad\widehat f(x)=f(x).
$$

Les crochets valent 1 si la décision appartient à l'ensemble indiqué et 0 sinon. Le protocole compare les objectifs sur toutes les décisions, y compris les décisions infaisables. Les calculs du vérificateur sont exacts pour ces petites instances. Cette définition accepte une autre écriture du même ensemble faisable. Elle peut aussi accepter deux formulations dont les ensembles faisables sont vides pour des raisons différentes. Nous rapportons donc séparément les résultats sur les références faisables.

Le vérificateur transmet au plus trois décisions témoins par cas. Pour chaque décision retenue, il indique le désaccord de faisabilité ou l'écart de valeur de l'objectif. Le message contient des exemples concrets d'erreur et laisse au modèle le choix de la correction.

### Comparaison appariée

Les trois méthodes commencent par la même proposition. Chaque méthode dispose d'un second appel, avec la même limite de 512 jetons de sortie par appel.

**Tableau 1. Comparaison des trois procédures à deux appels.**

| Méthode | Second appel | Proposition retenue |
|---|---|---|
| Génération directe | Nouvelle proposition à partir de la demande | Priorité au format valide, puis score moyen des jetons |
| Auto-révision | Demande, première proposition et consigne générique de relecture | Seconde proposition si son format est valide, sinon première valide |
| Révision guidée | Demande, première proposition, message du vérificateur et consigne propre au guidage | Même règle que pour l'auto-révision |

Le contraste principal porte sur les procédures de révision guidée et d'auto-révision telles qu'elles sont définies ici. Les deux procédures diffèrent à la fois par leur consigne de révision et par la présence du message de vérification. Elles appliquent la même règle de sélection, y compris quand la révision est moins fidèle que la première proposition. La génération directe à deux candidats sert de comparaison secondaire. Pour départager les deux candidats de la génération directe, la règle utilise la moyenne des log-probabilités des jetons choisis, telle que rapportée par le moteur de génération. Cette règle de sélection fait partie de la comparaison. L'auto-révision générique teste un second appel de relecture. Self-Refine étudie une procédure itérative qui produit son propre retour de révision [3].

### Corpus, gel et critère de décision

Le développement utilise huit cas. Le test comprend vingt instances de quatre à sept variables, réparties en dix combinaisons de familles de contraintes, à raison de deux instances par combinaison. Les familles élémentaires étaient connues au développement. Dix textes sont en français et dix en anglais. Dix-sept références sont faisables. Un second rôle a annoté les demandes sans voir les annotations de l'auteur du corpus. L'accord a porté sur les vingt références avant la génération. La séparation concerne les entrées des deux rôles. Une annotation humaine et indépendante des modèles reste à établir.

Le même modèle de 4 milliards de paramètres, Qwen3-4B-Instruct-2507, est utilisé dans tous les bras. Les réglages, invites et règles de sélection sont fixés avant le test. Le critère principal, désigné H19 dans le protocole, exige au moins quatre cas fidèles de plus avec guidage qu'en auto-révision et au plus une régression parmi les propositions initialement fidèles. Cette règle s'applique aux vingt cas fixés. Le détail des réglages et des coûts figure dans le supplément.

## Résultats

### Fidélité des formulations

**Tableau 2. Nombre de formulations fidèles selon la procédure et la faisabilité de la référence.**

| Condition | Fidèles sur 20 | Fidèles sur 17 cas faisables | Fidèles sur 3 cas infaisables |
|---|---|---|---|
| Proposition initiale | 13 | 10 | 3 |
| Génération directe | 15 | 12 | 3 |
| Auto-révision | 12 | 9 | 3 |
| Révision guidée | 13 | 10 | 3 |

Le critère H19 échoue. La révision guidée gagne 1 cas par rapport à l'auto-révision, pour un seuil fixé à 4. Elle produit 1 régression parmi les 13 propositions initialement fidèles. Le nombre de régressions reste dans la limite prévue. Les 80 appels distincts du test ont fourni une proposition au format valide. L'accord de format permettait d'examiner les erreurs de formulation dans tous les bras. Les trois références infaisables satisfont le critère de fidélité dans les quatre conditions. La qualification des contraintes individuelles sur ces trois cas demeure indéterminée.

### Une contrainte retrouvée, une régression

Dans un cas à quatre éléments, la demande imposait d'en retenir au moins deux. La proposition initiale admettait $x=(0,0,1,0)$. Le vérificateur a signalé que cette décision satisfait le candidat alors que la référence l'exclut. La révision guidée a ajouté la contrainte
$$
x_0+x_1+x_2+x_3\geq 2.
$$
L'énumération a ensuite confirmé l'accord complet sur cette instance. Ce cas illustratif a été choisi après le test. Les six autres propositions initiales infidèles sont restées inchangées avec le guidage.

Sur une autre instance, les deux procédures de révision ont remplacé un poids correct de 46 par 48. Le vérificateur avait indiqué au bras guidé que sa proposition initiale ne présentait aucun contre-exemple. Les solutions optimales sont restées les mêmes, malgré l'écart entre les valeurs d'objectif du candidat et de la référence. Un contrôle limité à l'identité des solutions optimales aurait laissé passer cette erreur.

### Accord entre solveurs

Deux méthodes classiques, une recherche exhaustive et le solveur de programmation linéaire en nombres entiers HiGHS, ont traité les formulations initiales et finales. Elles concordent sur les 80 évaluations, dont 27 portent sur une formulation infidèle. L'accord des solveurs porte sur le modèle qui leur est transmis. Une formulation identique peut être comptée dans plusieurs conditions. Les temps et les coûts par méthode figurent dans le supplément.

## Discussion

Une correction en révision guidée est vérifiable. Le bilan tient aussi compte des régressions et des erreurs laissées inchangées. Dans ce test, le faible écart face à l'auto-révision générique et le résultat de la génération directe justifient d'évaluer séparément le choix du message, la capacité du modèle à le traduire en modification et la règle de sélection de la proposition finale. Les données actuelles décrivent une seule configuration de ces choix.

L'énumération complète donne une référence exacte sur les petites instances à condition que l'annotation soit correcte. Son coût augmente comme le nombre de décisions binaires, soit $2^n$. Les observations proviennent d'un corpus synthétique de convenance, d'un seul modèle et d'une réalisation par cas et condition, avec une graine fixée pour chaque appel. Elles décrivent le corpus étudié. Une estimation de la variabilité exigerait de nouvelles instances et des répétitions de génération. Les écarts entre langues restent descriptifs, car les mêmes instances n'ont pas été traduites et appariées. Le coût humain de préparation des références reste à mesurer.

Le point de comparaison avec les travaux existants dépend de l'objet vérifié. Opt-Verifier contrôle la structure du modèle et la validité de ses solutions [4]. SOVER vérifie, pour des reformulations linéaires mixtes mises en correspondance, l'accord des ensembles faisables et la préservation de l'ordre des valeurs de l'objectif [5]. Ici, l'égalité numérique de l'objectif sur chaque décision sert à évaluer une révision guidée après une première formulation.

La même distinction entre conformité de l'artefact et fidélité à une référence motive une application aux séquences Rydberg. Dalyac et ses coauteurs documentent des erreurs d'observable et d'association des bits aux atomes dans une chaîne agentique [6]. Nous avons qualifié séparément un prototype local de vérification des commandes Pulser et d'observables déclaratives sur des cas déterministes. L'effet du filtre sur des candidats effectivement générés et le coût de la couverture correcte restent des questions pour une étude prospective. Le supplément donne le périmètre et les résultats de la qualification.

## Conclusion

Sur les vingt problèmes étudiés, la révision guidée obtient un cas fidèle de plus que l'auto-révision générique, en deçà du seuil fixé à quatre. L'évaluation exhaustive met en évidence une réparation et une régression. Ces observations motivent la mesure conjointe des corrections et de la conservation des formulations déjà fidèles.

## Qualification distincte du 23 décembre 2026

Les [rejeux historiques de deux corrections publiques](../runs/20261223-phase-ii-history/summary.md) illustrent une limite du contrôle de structure. Une distribution de mesure peut perdre sa queue sans perdre de tirs et une compilation peut déplacer la mesure sans modifier son format. Les références sémantiques et une revue ciblée détectent les deux écarts. Cette analyse rétrospective ne modifie ni le corpus ni les résultats de C19. Elle ne permet pas de conclure à un gain pour les agents.

La [qualification des sondes](../runs/20261223-phase-iii/summary.md) établit dans Lean la taille minimale des suites de préparations pures pour une classe de conjonctions. Sur douze tables internes, la stratégie de contraste trouve deux des quatre erreurs mais laisse les quatre cas corrects indécis et lit toute la référence. Le coût total et la portée des abstentions conditionnent donc l'interprétation de toute économie de requêtes.

## Identification sous promesse structurelle

Sur douze sites, distinguer les 78 supports de taille un ou deux demande huit préparations binaires fixes. Avec choix adaptatif, sept questions suffisent et sont nécessaires au pire pour les singletons et paires. Chaque question interroge les deux fonctions sur la même entrée. Inclure les triples porte le minimum fixe à douze. La [preuve](../phase4/README.md) utilise les exclusions numériques des paires. Lean vérifie séparément la borne de masse d’un histogramme entier unique pour la famille de tous ordres. La [précision nécessaire](../phase4/NOISE.md) dépend de l’écart entre réponses et du modèle d’erreur.

Dans la [calibration interne](../runs/20261223-phase-iv/summary.md), chaque méthode dispose de huit observations appariées. Sous la promesse de conjonctions positives de taille un ou deux, le plan fixe et le choix adaptatif détectent les douze erreurs et certifient les douze accords. Le plan fixe consomme moins d’appels sur les erreurs. Aucun accord général ne découle de ces observations partielles sans hypothèse sur les fonctions. La comparaison humaine reste ouverte.

## Profondeur adaptative à largeur arbitraire

Pour n sites et des supports de taille un ou deux, un chemin d’accord doit identifier un support unique. Sinon, deux supports distincts pourraient suivre ce chemin ensemble. La profondeur optimale se situe donc entre le plafond du logarithme binaire de n(n+1)/2 et cette valeur augmentée de un. La borne supérieure provient du codage ordonné du premier site, puis de la localisation du dernier. Sur 2^m−1 sites, pour m au moins égal à trois, la question supplémentaire est nécessaire. Le noyau Lean vérifie cette obstruction pour le modèle d’identification.

Les [arbres et leur prolongement par blocs](../phase5/README.md) atteignent la borne récursive jusqu’à 2 044 sites. La récurrence exacte de décision demeure potentiellement exponentielle en général. Cette analyse concerne l’accès par interrogations. Lorsque le code est disponible, un [analyseur restreint](../phase5/STRUCTURE.md) retrouve directement les sites des deux callbacks étudiés. Sur les 442 histogrammes simulés du premier, ses valeurs concordent avec les observations. La [comparaison avec des experts](../phase5/TRIAL.md) attend des dossiers inédits sous garde indépendante.

## Capacité et observables connexes

Les [certificats comprimés](../runs/20261223-phase-vi/summary.md) atteignent la capacité de comptage récursive à chaque profondeur jusqu’à 30. Le doublement étend la plage exacte à 65 532 sites. Lean vérifie le doublement, les invariants d’adjacence et un témoin concret à quatorze sites. Les grands arbres sont vérifiés en Python. Dans le problème classique, les singletons se codent par une étiquette auxiliaire qu’il faut interdire de tester. La [différence](../phase6/SEPARATION.md) coûte une question sur un résidu à 31 hypothèses. La preuve générale de suffisance reste ouverte.

Dans le [tutoriel antiferromagnétique](../phase6/CURRENT.md), la formule par déplacement spatial exclut les variances locales. Le calcul périodique les inclut. Sur deux préparations, les conventions inversent le classement. Le contraste entre deux superpositions orthogonales conduit à une autre limite. Les observations diagonales ne suffisent pas à certifier la phase relative. Une [mesure de parité complémentaire](../phase6/FIDELITY.md) donne une borne de fidélité sous des hypothèses explicites. Aucune atteignabilité expérimentale ni décision externe sur la convention retenue ne se déduit de ces calculs.

## Deux impulsions admissibles changent de rang

La [phase VII](../runs/20261223-phase-vii/summary.md) compile séparément deux lectures des équations et le code périodique du tutoriel antiferromagnétique. Sur 256 impulsions, deux ont été retenues avant vérification avec le simulateur natif. La lecture spatiale signée donne 0,346 et −2,781. Les bornes positives donnent 0,083 et −1,085. Le code donne 0,131 et 0,912. Le choix du meilleur candidat change donc en simulation idéale. Pour une seconde paire choisie après observation, pondérer également chaque paire ordonnée ou chaque déplacement change la décision même sans variance locale ni antipode répété. La convention voulue et l’effet sur une optimisation complète restent inconnus.

Pour les questions adaptatives, un préfixe de deux niveaux conforme au comptage à 30 sites peut laisser 63 hypothèses impossibles à partager entre deux branches de capacité 32. Les [critères de complétion](../phase7/COMPLETION.md) ferment tous les résidus R(a,b) pour a ≤ 4. Pour a = 5, le comptage est atteint sauf aux valeurs b = (16^j − 16)/5 pour j entier positif, où une question supplémentaire suffit et est nécessaire. Le [critère récursif de protection](../phase7/DUMMY.md) s’applique à tout graphe fini de candidats. La suffisance de la récurrence initiale reste ouverte.

## De la comparaison locale à la préparation finale

Dans la [phase VIII](../runs/20261223-phase-viii/summary.md), chaque convention a guidé douze recherches bayésiennes appariées de 120 impulsions. Sur les gagnants réévalués par le simulateur natif, la probabilité moyenne des deux damiers atteint 48,66 % pour la somme signée, 35,57 % pour les bornes positives et 54,37 % pour le code périodique. Les distributions des gagnants périodique et signé ont une distance moyenne en variation totale de 0,256. La différence de moyennes de 5,71 points entre ces deux méthodes reste incertaine sur douze blocs. La recherche utilise une dynamique approchée et cet indicateur ignore la phase relative. Une divergence documentaire peut donc avoir une conséquence expérimentale, sans que la lecture littérale produise nécessairement le meilleur état pour le critère choisi.

Sur quatre autres notebooks sélectionnés avant lecture des cellules, la grammaire figée ne mène à aucune comparaison complète. Une piste sur l’interaction en puissance inverse six conduit après analyse à une divergence dans le calcul de l’amplitude du tutoriel MWIS. La boucle ignore une paire non adjacente et applique un facteur dix. Sur la géométrie reproduite, seule la multiplication change le maximum. Cette investigation après sélection reste distincte de la performance autonome.

Enfin la [construction générale](../phase8/GROWTH.md) suffit dès que T(a)+ab+3ah ≤ 2^h. Elle limite la perte par rapport à la largeur de comptage à 3h sites. La [formalisation](../phase8/FORMAL.md) réduit cette garantie au théorème des rectangles de [Chang et Hwang](https://doi.org/10.1137/0602005) et établit directement le cas à cinq. À six sites universels, la preuve écrite donne comme seules exceptions b = (4^j−22)/6 pour j entier au moins trois. La valeur de la largeur maximale à toute profondeur reste ouverte.

## La masse des damiers ne détermine pas leur cohérence

La [phase IX](../runs/20261223-phase-ix/summary.md) compare les trois conventions sur trois géométries de huit sites et trois conditions de lecture et de commande. Pour deux amplitudes α et β, la masse vaut |α|²+|β|² et la fidélité à la superposition de phase nulle vaut |α+β|²/2. Les données de lecture dans une seule base laissent le terme d’interférence indéterminé. Sur le rectangle, une réflexion du registre préserve l’évolution et échange les deux damiers. Sur le carré privé d’un coin, le score périodique donne en moyenne 47,48 % de masse et 7,20 % de fidélité contre 46,59 % et 12,91 % pour le score signé. Sur l’ensemble des géométries, les intervalles appariés des deux écarts incluent zéro. Une [décomposition exploratoire](../runs/20261223-phase-ix/summary.md) explique la baisse de 5,71 points sur le carré amputé. La perte supplémentaire liée à la phase relative atteint 6,89 points malgré un meilleur équilibre des amplitudes. Huit parités idéales après inversion sélective permettent de retrouver le terme d’interférence en simulation. La faisabilité matérielle de ces changements de base reste ouverte. Une spécification de préparation doit expliciter la phase visée et les mesures capables de la contrôler.

La [formalisation du théorème des rectangles](../phase9/RECTANGLE.md) ferme la preuve Lean de la borne 3h et la classification à six sites est désormais vérifiée. Une [réserve périodique](../phase9/FRONTIER.md) réduit la borne à h−7 dès h=32 sur papier. Le [cas à sept](../phase9/SEVEN.md) montre comment un sous-problème impossible peut invalider une première coupe compatible avec le comptage. L’égalité générale reste ouverte.

La [représentation commune](../phase9/SEMANTIC.md) compare des paires d’indices munies de multiplicités, une puissance radiale, un facteur et une réduction. Sur cinq notebooks publics, elle retrouve un extrémum déjà étudié et s’abstient quatre fois. Le champ d’interaction QUBO concorde sur dix paires. L’écart entre médiane de la matrice et médiane des termes positifs, identifié après inspection, demande une décision sur le domaine physique.

## Ce que la lecture physique identifie

La [réplication de phase X](../runs/20261225-phase-x/summary.md) porte sur douze nouvelles graines. Sur le carré amputé, la différence de fidélité périodique moins signée vaut −0,30 point en moyenne sur quatre conditions. Le signe varie après omission d’une graine. Sur les trois conditions communes à la phase IX, la différence vaut −0,63 point. La décision à 96 000 tirs idéaux est une abstention. La sélection directe de la masse améliore la masse et réduit les défauts sur les douze moyennes par graine face aux deux scores spatiaux.

La [preuve de diamètre](../phase10/IDENTIFY.md) caractérise les différences indiscernables de cohérences réelles à populations fixées. Avec deux partitions de commande, une coupure minimale quantifie l’ambiguïté d’une paire. La [rotation analogique naïve](../phase10/DEVICE.md) invalide les seize intervalles resserrés sur des sélections antérieures. Une [lecture à neuf phases](../phase10/ROBUST.md) limite le biais absolu à 0,011581 pour tout état du carré amputé, dans le modèle non filtré à gain constant de 0,99 à 1,01. La validation matérielle reste ouverte.

Le [dernier transfert](../phase10/DISCOVERY.md) retrouve des fonctions sur deux extraits sur sept. La revue ultérieure fournit des [seuils biséparables exacts](../phase10/THRESHOLD.md) pour deux estimateurs. Ces résultats analytiques ne mesurent pas une capacité autonome de diagnostic. Les arbres atteignent séparément la capacité jusqu’à la profondeur 33 par rejeu Python, puis le doublement étend la plage exacte à 185 360 sites.

## Quand le protocole efface la différence scientifique

La [phase XI](../runs/20261225-phase-xi/summary.md) n’établit aucune réfutation autonome dans le lot primaire. Sur quatre sorties identifiées, la somme des minima est confondue une fois avec le carré du coefficient de Bhattacharyya. L’ajout de lois partiellement superposées et de totaux distincts sépare ces hypothèses. La revue de R02 met au jour une perte de discrimination en amont. Appliquer H partout puis permuter les mots par CX laisse le produit uniforme inchangé. Les erreurs de Pauli ne changent pas la loi Z. La distance en variation totale en base X atteint 0,205 sur trois sites dans la reconstruction. Sur douze [circuits supplémentaires](../phase11/CIRCUITS.md), huit interventions de phase sont retrouvées et vérifiées, toutes sur Bell ou GHZ.

La [caractérisation minimax](../phase11/COMPLEX.md) relie les bases locales et la précision de la fidélité optimisée. Avec populations uniformes connues et K=n+1 bases produits supplémentaires fixes, une erreur maximale ε en variation totale par base conduit au risque optimal min(2⁻ⁿ⁻¹,2ε/[K sin(π/(2K))]). La rigidité des menus minimaux permet de distinguer nombre de bases et conditionnement. Le régime adaptatif bruité est ouvert.

Sur le carré amputé, la [lecture filtrée](../phase11/FILTER.md) de phase X manque le chat positif de 12,87 points. La commande redessinée borne le biais à 0,422 point sous gain statique et 1,367 point sous rampe linéaire entre 0,99 et 1,01. Elle suppose une mémoire initiale nulle. Si le profil varie par tir, le choix de phase doit rester uniforme conditionnellement à ce profil. Une séquence fixe fournit un contre-exemple à 2,72 points. Ces preuves portent sur le modèle. Aucun essai matériel. Les [exclusions à sept](../formal/SevenLower.lean) et la [correction du détecteur](../formal/RandomReadout.lean) sont vérifiées en Lean. Le rejeu Python atteint la profondeur 34.

## Disponibilité des données et du code

Le supplément rassemble le protocole détaillé, les réglages, le cas illustratif complet et les liens vers les résultats agrégés et les traces. Le texte de l'article et ses tableaux sont reconstruits à partir d'une source versionnée et des résultats agrégés. [Supplément de reproductibilité](supplement-c19.md).

## Références

[1] A. AhmadiTeshnizi, W. Gao, H. Brunborg et al. « OptiMUS-0.3: Using Large Language Models to Model and Solve Optimization Problems at Scale ». Prépublication, 2026, version 4. [arXiv:2407.19633v4](https://arxiv.org/abs/2407.19633v4).

[2] A. Solar-Lezama, L. Tancau, R. Bodik, V. Saraswat et S. Seshia. « Combinatorial Sketching for Finite Programs ». ASPLOS, 2006. [Texte de l'article](https://people.csail.mit.edu/asolar/papers/Solar-LezamaTBSS06.pdf).

[3] A. Madaan, N. Tandon, P. Gupta et al. « Self-Refine: Iterative Refinement with Self-Feedback ». Advances in Neural Information Processing Systems 36, 2023. [Actes de NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2023/hash/91edff07232fb1b55a505a9e9f6c0ff3-Abstract-Conference.html).

[4] H. Liu, J. Wang, B. Niu et al. « Opt-Verifier: Unleashing the Power of LLMs for Optimization Modeling via Dual-Side Verification ». ICML, 2026. [Actes de l'ICML](https://proceedings.mlr.press/v306/liu26el.html).

[5] S. Bhattacharyya et M. Baranwal. « SOVER: Formal Certification of Optimization Reformulations via LLM-Assisted SMT Verification ». Findings of EMNLP, 2026, p. 40213–40230. [Actes de la conférence](https://aclanthology.org/2026.findings-emnlp.1886/).

[6] C. Dalyac, A. Dauphin, L. Henriet et C. Jurczak. « Lowering the implementation barrier of neutral-atom quantum computing with agentic workflows ». Prépublication, 2026, version 1. [arXiv:2607.25834v1](https://arxiv.org/abs/2607.25834v1).

## Le coût d’une observation discriminante

La [phase XII](../runs/20261227-phase-xii/summary.md) mesure le nombre de sites dont la base doit changer pour détecter un canal. Sur un circuit de Clifford soumis à des remplacements locaux indépendants, il suffit de minimiser le nombre de facteurs X et Y dans un stabilisateur atténué. La nécessité suit de la décomposition de chaque effet admissible en produits de Pauli. La mesure des autres sites en Z autorise même une opération collective sur les sites modifiés. Le modèle de bruit détermine largement la difficulté. Avec du bruit après chaque porte et une loi uniforme sur les sites actifs, un axe suffit. Avec du bruit après la seule porte initiale de la préparation GHZ par diffusion, les n axes sont nécessaires. Sur onze circuits de transfert, le seul contraste perdu en Z concerne un générateur de nombres aléatoires. Le diagnostic suggère une expérience de calibration. La loi uniforme est conforme à la fonction recherchée.

Sur le carré amputé, la lecture filtrée commence désormais après la préparation sur une même grille temporelle. La référence est l’état atteint après l’attente lorsque les commandes de lecture sont remplacées par zéro à longueur fixe. La borne tient compte de l’effet des commandes futures sur l’interpolation. Avec 208 ns d’attente supplémentaire, le biais sous rampe est inférieur à 1,795 point dans le modèle unitaire. Le gain de séparation temporelle réduit le temps disponible pour préparer un état intéressant.

La [borne adaptative](../phase12/ADAPTIVE.md) porte sur un autre régime. Pour des populations strictement positives connues et n+1 bases produits supplémentaires, l’adaptation déterministe conserve le coefficient minimax du balayage régulier à petite erreur. L’adversaire retarde le choix du centre de deux états compatibles jusqu’à la dernière base. Pour n impair, la géométrie des directions extrêmes donne l’égalité exacte sur un intervalle non quantifié.

## Identifier le paramètre effectivement mesuré

La [phase XIII](../runs/20261227-phase-xiii/summary.md) illustre deux échecs distincts. Dans A03, le circuit mesure une grandeur différente de la prédiction annoncée. La propagation de ZZ à travers CX ramène l’observable au seul site cible. Le bruit sur la commande avant CX n’affecte donc pas la corrélation. À décroissance théorique 1/2, la valeur attendue vaut 5/8. Dans A08, la coordonnée ajustée est absente de la commande physique. Douze abscisses indexent douze répétitions de la même loi. La règle sur le coefficient de dérive déclenche 956 alertes en mille simulations nulles, dont 888 malgré deux critères d’information défavorables. L’introduction d’une durée dans le canal et d’une base sensible aux cohérences restitue le profil de décroissance choisi. Ce contrôle positif ne valide aucune interprétation microscopique.

Ces résultats proviennent de la revue. L’analyse gelée ne découvre aucune contradiction scientifique dans le premier lot. Sa seule prédiction quantitative réussie survit à la compilation malgré un changement des portes exposées au bruit. Un second système, révisé après la revue, retrouve le défaut de largeur et les boucles inertes sur les sources de développement. Huit autres dépôts ne fournissent aucun cas positif dans ces catégories. L’évaluation future doit mesurer la découverte sur des expériences complètes sous garde externe.

Sur le dispositif analogique, les 940 ns disponibles suffisent à atteindre un recouvrement carré de référence supérieur à 0,9224 en régime nominal. Même sous gain de préparation variable de ±1 %, la borne de 0,6491 excède la limite biseparable de 1/2 dans le modèle unitaire. Le calcul du [test conditionnel](../phase13/PREP.md) exploite cette marge sous un modèle dissipatif hypothétique. Il s’agit d’une prédiction expérimentale.

Enfin, deux réponses possibles à l’avant-dernière requête du même expérimentateur contraignent deux mesures finales distinctes. La [preuve proposée](../phase13/THEORY.md) s’appuie sur cette contrainte pour étendre aux tailles paires l’égalité du risque adaptatif déterministe avec le risque du balayage régulier à petite erreur. Le [jeu scalaire](../phase13/GAME.md) réduit la recherche du seuil universel à des populations uniformes.

## XIV. Choisir la préparation qui départage deux interprétations

Dans [C08](../phase14/REVIEW.md), le commentaire désigne un X contrôlé. L’appel applique un Z contrôlé. Sur l’état préparé, le premier donne 000 ou 100 à parts égales. Le second donne toujours 100. Le code est cohérent avec une estimation de phase de Z. Remplacer la porte en suivant le commentaire modifierait donc la mesure. L’intention reste inconnue.

Le [transfert gelé](../runs/20261228-phase-xiv/summary.md) a manqué ce cas et les sept autres fichiers ont également donné lieu à une abstention. La reconstruction rétrospective retrouve huit écarts sur douze comparaisons de corrélation et deux séries ajustées sur un temps absent des commandes. Le succès rétrospectif laisse ouverte la question centrale de la découverte autonome.

Pour C08, si l’on conserve uniquement le registre de comptage, choisir la préparation revient à choisir une mesure binaire sur deux états purs connus. La [réduction](../phase14/PROBES.md) relie le diagnostic à la discrimination adaptative étudiée par Acín et ses coauteurs. À probabilités initiales égales sur deux essais idéaux, l’erreur vaut 12,5 % avec la préparation initiale, 8,37 % avec la meilleure préparation identique et 6,70 % en adaptant la seconde à la première observation.

La calibration impose une autre limite. Les [lois explicites](../phase14/PHYSICAL.md) de deux hypothèses élargies coïncident sur les 256 mots rapportés malgré des occupations initiales distinctes. Elles autorisent des canaux différents sous contraintes marginales identiques. Une calibration jointe ou des contraintes physiques supplémentaires pourraient exclure ces témoins. Le calcul à 5 MHz révèle en outre la dépendance de la lecture à la bande passante.

Enfin, la [reconstruction quantitative](../phase14/AUDIT.md) propose des intervalles suffisants explicites pour le risque adaptatif déterministe. La réduction des pertes extrêmes à des moyennes de permutations et l’étude de deux dernières mesures distinctes interviennent à des étapes séparées. La preuve analytique attend une revue externe. Les identités algébriques vérifiées en Lean ont une portée plus restreinte.

## XV. À quelle étape le contrat s’applique-t-il ?

Les [trois évaluations](../runs/20261228-phase-xv/summary.md) distinguent trois difficultés. Deux lois de mesure sont retrouvées sur dix dans la première. La seconde ne produit aucune réponse angulaire sur dix fichiers. Dans la troisième, le système reconstitue huit états dans sept fichiers sur douze. Ses deux alertes concernent la même préparation de Bell, valide avant le codage puis défaite par le décodage. La comparaison portait sur le mauvais instant. Aucun de ces essais ne confirme une contradiction scientifique découverte de façon autonome.

La revue de [E09](../phase15/SECOND_REVIEW.md) identifie un autre mécanisme. Le programme crée la superposition sur le site 1 et emploie le site 0, resté à zéro, comme contrôle des deux portes suivantes. L’espérance idéale de la somme de Pauli visée tombe de quatre à zéro. Quatre modifications minimales portant chacune sur deux appels rétablissent la cible dans la famille explorée. Pour ce couple d’états, un [test local adaptatif](../phase15/METHOD.md) accepte toujours la cible et accepte la préparation erronée avec probabilité 1/4. Cette valeur atteint la borne collective sous cette contrainte. Le meilleur choix fixe de bases de Pauli accepte l’erreur avec probabilité 1/2.

La [calibration conjointe](../phase15/PHYSICAL.md) ajoute une observation de référence au signal scientifique. En retranchant sa fréquence pondérée, on élimine une réponse inconnue commune aux deux expériences, à la dérive près. La distance entre les deux classes projetées se calcule exactement dans le régime spécifié. Pour un plancher de réponse de 0,80, une fuite maximale de 0,10 et une dérive nulle, 38 693 tirs suffisent selon la borne de Bernstein. Ce calcul reste conditionnel à la stabilité des mesures et à des garanties physiques à établir.

## XVI. Quelle partie du registre la réparation concerne-t-elle ?

Dans la [cohorte primaire](../runs/20261228-phase-xvi/summary.md), aucune réparation autonome ne satisfait le critère annoncé. La cohorte exploratoire isole un écart de portée. Avant lecture, le système détecte que H05 laisse le registre séparable et propose une porte de Hadamard. Deux sites deviennent intriqués. Les autres restent dans leur état zéro. Après lecture, une substitution de porte prépare un état GHZ sur le registre entier. Les deux interventions répondent à des questions scientifiques distinctes.

La [mesure conjointe](../phase16/CALIBRATION.md) réduit le budget suffisant à 130 tirs dans le modèle idéal. La stabilité de la réponse du détecteur et la borne sur les faux vides restent à mesurer. La comparaison sous garde indépendante reste ouverte.

## XVII. Que perd la réduction à une seule variable ?

Sur [deux cohortes](../runs/20261228-phase-xvii/summary.md), aucune réparation prospective ne satisfait toutes les obligations. Dans I10, une assertion correcte après la première porte présente une fidélité de 1/4 à la lecture. Le suivi du registre doit conserver le point exact où la prédiction est formulée.

La revue de J04 met en évidence une autre perte. Pour deux couches dont les réponses linéaires ont des pentes b et c, la régression sur la moyenne des facteurs laisse un terme (c−b)/6 à l’origine. [Six profils](../phase17/PROFILES.md) annulent tous les termes quadratiques sous la contrainte de contraste. Leur variation totale minimale vaut 7/2. Le contrôle quadratique uniforme obtient un biais inférieur sur les quatre essais synthétiques.

Pour la [fidélité GHZ](../phase17/SHARP.md), deux résumés fixent un intervalle exact. Dans un exemple, la conservation de la distribution des mots en base Z réduit cet intervalle de [9/20,13/20] à la valeur 11/20. Les bornes de population et la couverture statistique des fréquences empiriques constituent deux questions distinctes.

## XVIII. Quand faut-il changer la mesure ?

Sur [59 fichiers déjà étudiés](../runs/20261229-phase-xviii/summary.md), le système retrouve H05 et la substitution d’une porte contrôlée. La question expérimentale dépend des hypothèses retenues. Les deux réparations et la préparation initiale se distinguent à partir des populations dès trois sites. Une quatrième hypothèse, le mélange incohérent des deux mots constants, impose une mesure de la cohérence.

Avec des préparations idéales indépendantes et des bases locales X ou Z, [le choix adaptatif](../core/ADAPTIVE.md) porte l’exposant binaire optimal de 2/3 à 1. Pour quatre tirs et une loi a priori uniforme, le risque passe de 27/256 à 63/1024. La réduction à trois sites et la limite asymptotique font l’objet de preuves écrites. Lean vérifie le calcul fini sur la table réduite. La validation expérimentale reste ouverte.

## XIX. Quelles distinctions subsistent lorsque la loi de mesure varie ?

Les [deux lectures internes](../xix/REVIEW.md) convergent sur 58 des 59 fichiers déjà examinés. L’une des trois alertes communes correspond à une contradiction explicite retrouvée par le système. Les deux autres dépendent du domaine ou du sens donné à une paire de Bell. Pour le codage angulaire à deux sites, la concurrence vaut |cos(x₀) sin(x₁)|. Une entrée séparable réfute la promesse universelle tout en laissant ouverte la possibilité d’intriquer les sites pour d’autres valeurs. La qualification échoue. Aucun cas inédit n’a été ouvert.

Dans le modèle idéal à quatre hypothèses équiprobables, [la preuve adaptative](../formal/AllCopies.lean) donne, pour tout h, une erreur minimale de 2^(−h) − 4^(−h)/4. Si la loi conditionnelle de chaque observation varie dans un ensemble compact convexe, [la limite minimax](../xix/GENERAL.md) avec décision terminale randomisée se ramène à un programme linéaire sur les groupes d’hypothèses compatibles avec une même loi pour chaque réglage. Dans le modèle de variation totale, l’erreur limite passe successivement de 0 à 1/2, 5/8 puis 3/4 aux rayons 1/4, 3/8 et 5/12. Ces seuils décrivent une famille d’incertitudes mathématiques. Leur usage expérimental reste subordonné aux [conditions de calibration](../xix/HARDWARE.md).
