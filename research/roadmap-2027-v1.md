# Vérifier la fidélité d'une intention scientifique · v1 · 22 décembre 2026

**Décision proposée.** Évaluer si un contrôle indépendant de la séquence et de la mesure réduit les erreurs scientifiques livrées sur des demandes inédites, tout en préservant les réponses correctes. La comparaison initiale porte sur le filtrage. Réparation, interprétation de texte et sélection du solveur ont des effets différents à mesurer séparément.

## Ce qui justifie le changement de priorité

- C11 perd 32 bonnes acceptations pour 32 mauvaises retirées (55/44 vers 23/12). Un taux d'erreur conditionnel aux seuls survivants cacherait le coût de cette sélection.
- C19 donne 15/20 en direct, 12/20 après auto-révision, 13/20 avec guidage. H19 échoue (+1 pour +4 requis, une régression). C28 reste clos après expiration à 180 s. C23 reste réservé et bloqué.
- P2-RYD-02 vérifie 18 cas construits (6 acceptations, 8 rejets, 4 abstentions). Ni prévalence naturelle, ni bénéfice pour des agents. [État historique](state.md).
- Les deux branches principales sont à 2e12e4331dee99f8be654d7e5917504d85624952. [Lean amont](https://github.com/karimelhoudaigui/quantage-research/actions/runs/49520026826), [Lean fork](https://github.com/fraware/quantage-research/actions/runs/49814085314) et [9+7 régressions Pulser](https://github.com/fraware/quantage-research/actions/runs/49814085818) ont réussi sur ce SHA. Le dernier workflow teste les sondes du dépôt.
- [Qualification formelle du fork](https://github.com/fraware/quantage-research/actions/runs/51116870755) à 645cb37edb2ad463811bbb4a9832db7e126d5e3c. Lean 4.30.0 vérifie sans axiomes la conservation du nombre de tirs et l'alignement des lignes décodées puis, pour une estimation acceptée, la validité du registre et de l'observable, un dénominateur positif et une valeur entre 0 et 1. Les décisions de validité sont des paramètres typés. 3 336 cas ordinaires, 24 grands comptes et 13 rejets concordent avec Python. Les entrées négatives sont rejetées dans le transport vers Nat. La complétude, le parseur Python, l'ordre du backend et les callbacks arbitraires restent hors preuve.
- [Qualification native du fork](native-order-v1.json). Avec la même cible physique z, le callback de première position passe de 1 à 0, tandis que la population nommée reste à 1. Une position et un identifiant ne sont donc pas interchangeables dans ce contrôle. Deux ordres et un état idéal ne couvrent pas les registres généraux. Le NO-GO de rétention sans bruit est inapplicable à la fidélité. Les deux qualifications sont sur des branches distinctes.

## Revue technique des cinq demandes amont

Instantané du 22 décembre, toutes ouvertes, fusionnables selon GitHub et sans revue soumise. La décision appartient aux mainteneurs. Dépôt [amont](https://github.com/karimelhoudaigui/quantage-research/pulls).

| PR et tête | Recommandation et limite |
|---|---|
| #3 bee08f2 | Intégrer d'abord la régression Python. Vérifier la présence de chaque suite, car une découverte vide peut réussir. |
| #5 5981b74 | Vérifier les rôles et restrictions avant #6. Déclarer des rôles n'assure pas leur indépendance. |
| #6 78fd00a | Conditionner à #5 et documenter le confinement réel, les coûts et les pannes. Les doublures ne prouvent pas ces propriétés. |
| #7 8fc7202 | Archiver comme compte rendu de trois spécialistes avec synthèse de secours. Ne pas compter une quatrième expertise indépendante. |
| #9 7278f3b | Intégrer comme instrumentation de confiance. Conserver le rejet temporel sous-jacent et la sortie non résolue distincts. La capture seule n'exécute pas le toolkit. |

## Programme et décisions d'arrêt

1. **Janvier — chaîne de mesure.** Relier chaque sortie brute à l'empreinte du registre, du contrat, de la séquence, du callback et du logiciel. Rejouer les mêmes comptes dans Lean et Python. Pour 1 à 4 sites, permuter l'ordre et cibler chaque site, puis chaque paire. Vérifier les contrôles négatifs (bits périmés, mauvais site, durée ajustée). Prouver la complétude du décodeur d'histogrammes et l'égalité à la somme sur tirs développés. Arrêt si l'association bit-site est ambiguë.
2. **Février — pilote de faisabilité, sous autorisation.** Douze familles neuves, neuf prises en charge et trois aux frontières, séparées des contrôles de développement et du confirmatoire. Deux annotateurs indépendants, arbitrage avant exposition aux sorties, juges aveugles aux bras. Enregistrer désaccords, incidents, temps et coûts. Aucun test d'efficacité. Définir les contrôles natifs applicables avant observation. Si le taux réel d'erreurs acceptées par P est ≤5 %, l'amélioration absolue visée est impossible. Le pilote seul ne permet pas de trancher ce point.
3. **T2 — comparaison sous garde indépendante.** Un artefact figé par famille indépendante tirée de la population définie. P applique les contrôles natifs convenus. Q conserve un sous-ensemble des acceptations de P après vérification, à artefact et callback identiques. Ajouter un constructeur déterministe, une ablation structure seule et une revue native forte à budget comparable. Préenregistrer population, version, hypothèses, puissance, limites et règle d'arrêt avant tout accès au test. Reconcevoir l'inférence si plusieurs observations par famille, quotas fixes ou corrélations.
4. **T3 — réparation.** Uniquement après identification d'erreurs évitables. Comparer auto-révision et contre-exemple localisé, mêmes candidats initiaux et budgets, rapporter les régressions. La règle imbriquée ci-dessous ne s'applique plus.
5. **T4 — transfert.** Tester sur Perceval une nouvelle correspondance modes–sorties avec oracle séparé, uniquement si les résultats précédents et l'audit d'antériorité le justifient. Publier aussi les résultats négatifs après revue et accord. Aucune conclusion de performance matérielle.

## Proposition statistique à ratifier

Sur N familles, compter les mauvaises acceptations supprimées, les bonnes perdues et les bonnes conservées, divisées chacune par N. Cibles strictes respectives >5 %, <5 %, >50 %. Une suppression non jugée est une perte possible. Un dossier absent reste dans N et coûte une perte possible. Une conservation non jugée ne rapporte rien. Les trois catégories créditées ou pénalisées sont disjointes. Le manifeste doit être figé et son lien aux artefacts audité hors du calcul.

[Calcul entier](../qualification/design.py) de trois queues binomiales unilatérales au seuil strict 0,05/3. La borne inférieure de puissance conjointe vaut max(0, 1 moins la somme des trois probabilités d'échec). Elle ne suppose pas l'indépendance des trois critères. Elle suppose des familles indépendantes et identiquement distribuées. [Décompte](../qualification/paired.py) limité au filtrage imbriqué.

- Même zéro perte exige 0,95^N < 1/60, donc au moins 80 familles. À 200, il faut au moins 18 mauvaises supprimées, au plus 3 bonnes potentiellement perdues et au moins 116 bonnes conservées.
- Scénarios hypothétiques (supprimées, perdues, conservées). À (15 %, 1 %, 70 %), borne de puissance 85,36 % à 200. À (10 %, 2 %, 60 %), 73,55 % à 400 et 99,21 % à 800. À (8 %, 3 %, 55 %), seulement 35,06 % à 800. Une borne faible ne démontre pas une puissance faible. Aucun de ces taux n'est estimé, aucune taille n'est adoptée.
- Reproduire avec `python -m qualification.design` et `python -m unittest qualification.test_design qualification.test_paired`. Consultation des cas réservés, inférence payante et QPU exclus. Le statut de soumission reste négatif.
