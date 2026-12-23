# P7-01 · Deux impulsions classées en sens contraire

Le [protocole](protocol.md) a été enregistré au commit b1e7894519362c7c53957cea28e4850ef38e1c10. Le [criblage](selection.json) a été gelé au commit e2a5174ccbdfb48827dc5913003bc97c68bb6949 avant le [premier calcul natif](https://github.com/fraware/quantage-research/actions/runs/51435958709) au commit 205bd6c7980b62a88284d7204715412fd06dc576. Le [résultat](native.json) reprend la ligne REPORT de ce calcul. Les relectures ultérieures contrôlent les populations à 0,0001 près, sans exiger les mêmes tirs.

## Mesure et préparation

Le [tutoriel](https://pulser.readthedocs.io/en/v1.9.0/tutorials/optimization.html) fixe le registre de douze sites, le canal global, la durée de 1 000 ns et six paramètres. Les cellules relues sont épinglées par empreinte. Le [compilateur restreint](../../phase7/CONTRACT.md) distingue les bornes du texte et celles de la formule. Il reconstruit séparément le calcul Python, puis compare les trois formes à l'expansion de phase VI. La convention périodique inclut les variances et deux décalages antipodaux équivalents. Le choix de la bonne convention scientifique exige un arbitrage.

| Définition | Impulsion 127 | Impulsion 54 | Meilleur score |
|---|---:|---:|---:|
| Déplacements signés | 0,346011 | −2,780613 | 127 |
| Deux coordonnées positives | 0,083298 | −1,085438 | 127 |
| Code périodique | 0,130716 | 0,911981 | 54 |

Le modèle approché a testé 256 vecteurs uniformes (graine 71223), avec symétrie du carré, interpolation PCHIP, découpage symétrique en 250 pas et développement du terme transverse à l'ordre sept. Sur 32 640 paires, 3 212 inversaient les deux classements spatiaux. La paire retenue maximise la marge minimale divisée par l'erreur type approximative de chaque différence à mille tirs (11,76). Cette sélection exclut toute interprétation comme test de significativité.

Deux séquences acceptées par AnalogDevice simulé ont été exécutées avec QutipBackendV2. Le code QuTiP du notebook a aussi été appelé sur chaque état. Les écarts en variation totale avec le modèle local raffiné à mille pas sont de 0,00165 et 0,00275. Ce contrôle numérique ne borne pas l'erreur physique. Le tir natif par lot de mille conserve les classements. À populations fixées, 2 000 paires de lots multinomiaux indépendants de mille tirs (graine 71225, mêmes données pour les trois scores) les conservent aussi. Borne inférieure binomiale unilatérale exacte à 95 % pour cet événement conditionnel, 0,05^(1/2000) ≈ 99,85 %. Aucun bruit instrumental, passage sur QPU, résultat d'optimisation ou avantage matériel mesuré. Les tableaux de probabilités et de tirs, ainsi que les versions installées, sont dans l'artefact temporaire pulse-comparison de la CI (30 jours).

## Arbres

La [preuve écrite](../../phase7/COMPLETION.md) établit des critères suffisants et situe à cinq le premier nombre de sites universels bouclés permettant un échec du comptage dans R(a,b). À 30 sites, un mauvais préfixe respecte toutes les capacités avant de bloquer. Le [rejeu](audit.json) examine les profondeurs 5 à 20. Sur [35 056 familles étiquetées](labelled.json) jusqu'à six sites avec ensemble de boucles fixé par sa taille, les 5 936 acceptations du critère ont toutes été confirmées par recherche indépendante sur masques. Les refus restent indécis. La suffisance universelle reste ouverte.

La [caractérisation récursive](../../phase7/DUMMY.md) détermine quand protéger une étiquette coûte exactement une question. Les [huit exemples](separations.json) incluent celui de phase VI. Quatre admettent une première coupe compatible mais échouent plus loin. Comparaison exhaustive à 252 instances étiquetées sur quatre sommets. Ces résultats ne sont pas certifiés dans Lean. Aucune revendication de priorité.

## Reproduction

Python local 3.12.16, NumPy 2.3.5, SciPy 1.17.0. Pour la simulation, suivre le [workflow](../../.github/workflows/phase7.yml) avec Pulser 1.9.0, QuTiP 5.3.1 et le dossier after au commit 03458f54d67d189f8f06217510838ad9c171d981 de Pulser. Le contrôle global des anciens fichiers exige le dépôt complet en CI. Aucun accès au cas réservé ni au pilote indépendant.

    export OPENBLAS_NUM_THREADS=1
    python -m unittest discover -s phase7
    python -m phase7.labelled
    python -m phase7.completion
    python -m phase7.dummy
    python -m phase7.screen
    python -m phase7.contract after
    python -m phase7.test_contract after
    mkdir -p evidence
    python -m phase7.native after evidence

## Diagnostic exploratoire après sélection

Les [données du premier calcul natif](native.npz.b64) reprennent le fichier native.npz de l'artefact 17706831381 en base64, accompagné de [ses versions](packages.txt). Les lignes suivent les impulsions 127 puis 54. Les colonnes correspondent aux entiers de 0 à 4095 en binaire sur douze chiffres, bit de poids fort en premier. La commande python -m phase7.ablation vérifie l'empreinte, convertit les probabilités flottantes enregistrées en masses entières de même dénominateur, puis recalcule les six valeurs de population et les six valeurs échantillonnées par arithmétique rationnelle. L'accord absolu est meilleur que 10⁻¹². Cette exactitude concerne les données enregistrées. L'intégration de Schrödinger reste numérique.

Le [retrait d'un terme à la fois](ablation.json) localise l'inversion sur cette paire. La contribution des variances de site vaut 0,070105 et 0,862965. Omettre seulement le décalage nul donne 0,060612 et 0,049016, ce qui rétablit le classement spatial. Omettre seulement le second antipode laisse le classement périodique inchangé. Le même diagnostic vaut sur le premier lot de tirs. Ce contraste choisi après observation ne prouve ni équivalence des autres termes ni validité d'une correction générale. Les facteurs de normalisation sur la superposition des deux damiers valent 48, 9 et 13 respectivement. Minimiser un moins le facteur de structure normalisé conserve donc la préférence observée dans chaque convention.

## Contre-épreuve sur la même grille

Analyse supplémentaire après observation du premier résultat. Sur les mêmes 256 vecteurs, 1 865 paires inversent les deux lectures spatiales contre chacune des quatre versions périodiques dans le simulateur approché. Même critère de marge minimale standardisée, étendu aux six scores. La paire 249 et 54 est fixée avant sa relecture native. Elle partage une impulsion avec la première comparaison et ne constitue pas un échantillon indépendant.

La commande python -m phase7.stress after evidence exécute les cellules 31 et 33 du notebook, avec la référence en damier, le vrai backend de simulation et mille tirs. Elle collecte les variables locales au retour de score pour vérifier la perte sur les mêmes tirs. Le contrôle porte sur l'inversion simultanée des populations et l'accord de la perte échantillonnée avec le code source. Le tir individuel est descriptif. Le rapport STRESS du journal et le fichier stress.json de la CI suivent cet ordre de colonnes pour les deux matrices.

1. Déplacements signés
2. Déplacements strictement positifs
3. Périodique du notebook
4. Sans décalage nul
5. Sans seconde occurrence antipodale
6. Sans les deux termes

Une réussite exclut que l'une de ces suppressions suffise à restaurer le classement spatial en général. L'identification de la bonne convention demeure distincte.

### Résultat de la contre-épreuve

Le [rejeu natif](https://github.com/fraware/quantage-research/actions/runs/51437871261) confirme l'inversion simultanée. Les pertes de la cellule 33 sont 0,995807 et 0,927782 sur les deux lots de mille tirs. La population spatiale signée donne −1,082255 et −2,780613. Même après retrait des deux termes, le calcul périodique donne −0,470902 et 0,000924. Le [rapport](stress.json) et les [données](stress.npz.b64) proviennent de l'artefact 17707306004. Exécuter python -m phase7.weighting pour la vérification indépendante.

Sur ce périmètre, la parité de l'indice est celle de la somme des coordonnées. Après les deux retraits, chaque paire ordonnée distincte apparaît exactement une fois avec le même signe que dans la lecture spatiale signée. Pour chaque déplacement δ, soit cδ la moyenne des covariances signées multipliées par quatre et nδ son nombre de paires. Les deux calculs valent alors respectivement Σ cδ et Σ nδ cδ / 12 sur les 48 déplacements non vides. Le poids relatif des déplacements suffit à changer la décision.

### Complément de combinatoire

La [classification à cinq sites universels](../../phase7/COMPLETION.md) donne une question de plus que le comptage exactement pour b=(16^j−16)/5 avec j entier positif. La commande python -m phase7.five régénère et contrôle les cinq [cas intermédiaires](five.json). La démonstration assistée par calcul utilise le théorème des rectangles de Chang et Hwang. La suffisance aux frontières générales reste ouverte.
