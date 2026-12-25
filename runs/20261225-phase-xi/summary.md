# P11-01 · Quelle mesure permet de réfuter une interprétation scientifique ?

[Protocole](protocol.md) enregistré à 5e83d5e7 sur la base 5f06abea. [Transfert](../../phase11/DISCOVERY.md) · [Circuits](../../phase11/CIRCUITS.md) · [Théorie](../../phase11/COMPLEX.md) · [Lecture filtrée](../../phase11/FILTER.md) · [Contre-exemple de dérive](../../phase11/LOCKED.md).

## Résultat principal et corrections

Sur douze extraits B, aucun diagnostic autonome ne réfute une affirmation scientifique dans son domaine documenté. Quatre correspondances en sortie, trois justes et une fausse. B09 calcule la somme des minima. La première méthode l’identifie à tort au carré du coefficient de Bhattacharyya. L’ancienne méthode échoue dans le premier enregistrement car le champ target manque. Un rejeu séparé avec valeur nulle retrouve deux sorties. Seize graines de hachage produisent quatre variantes de détail sur B09, mais les diagnostics en sortie sont identiques. La graine 4 reproduit l’archive. Les [prédictions originales](predictions.json) sont conservées.

Après correction et nouveau gel, sept extraits R sur douze donnent une correspondance statistique locale contre quatre pour la première version et zéro pour celle de phase X. R02 retourne 1 au lieu de 0,75 sur deux histogrammes de tailles 64 et 128. Les appels effectifs demandent des totaux identiques, ce qui exclut cet exemple si les tirs sont complets. Ces nombres concernent des extraits de convenance, avec une sélection et une appréciation internes. Aucun taux de détection ne s’en déduit.

La revue de R02 met en évidence un problème distinct. Toutes les portes H précèdent la chaîne CX. Le produit uniforme est invariant sous cette permutation. Toute insertion de Pauli se ramène à un Pauli terminal, laissant inchangée la loi Z uniforme. Le score complet sur deux histogrammes indépendants suit alors la même loi avec ou sans bruit dépolarisant. La [reconstruction indépendante](noise.json) sur deux et trois qubits, aux niveaux de compilation 0 et 2, donne une distance en variation totale inférieure à 2×10⁻¹⁵ en Z mais égale à 0,11944 et 0,20465 en X. Les puretés bruitées sont 0,78045 et 0,64077. Un autre objectif, préparer GHZ, conduit à supprimer les H sur les cibles. Les distances Z atteignent alors 0,05 et 0,12. Aucun code tiers exécuté. Aucun résultat historique attribué.

Sur douze circuits G supplémentaires, huit séquences extraites et huit expériences discriminantes validées sur vecteurs complexes. Toutes appartiennent aux familles Bell ou GHZ. Quatre abstentions. Une formule de documentation mal normalisée en G05 échappe au système. L’exécution prépare bien GHZ. Les [3 258 choix de bases](extension.json) contrôlent après revue le critère de complétion après Z, y compris sur des graphes chemins et des chats déphasés. Le pilote humain de phase V attend une garde externe. Aucune supériorité sur expert établie.

## Mesure et identification

Sur le carré amputé à huit sites, la commande de phase X soumise au filtre manque la cible de plus de 12,866 points sur le chat positif. La nouvelle commande emploie neuf phases, une attente de 352 ns, 54 segments de 80 ns et une garde de 180 ns. Elle part d’un registre fourni et d’une mémoire de filtre nulle. L’[émulation Pulser](filter_repair.json) obtient 0,99925947 sur la cible. Les [bornes statiques](filter_certificate.json) et [linéaires](filter_drift.json) concernent tout état d’entrée sous le modèle filtré spécifié.

| Gain par tir dans [0,99,1,01] | Biais absolu maximal garanti | Tirs idéaux suffisants | Tirs avec correction |
|---|---:|---:|---:|
| Constant | 0,004216151 | 470 496 | 701 760 |
| Rampe linéaire | 0,013661049 | 5 720 832 | 8 517 984 |

Budgets calculés pour une probabilité de signe erroné inférieure à 5 % sur les 96 entrées archivées, avec phases uniformes indépendantes à chaque tir et erreurs de détection indépendantes exactement calibrées pour la dernière colonne. Aucun de ces tirs n’a été exécuté. La procédure exploite les états connus. La décision prospective de phase X reste une abstention. Une dérive corrélée à une séquence déterministe de phases produit un [biais supérieur à 0,02720](adversary.json). Sur le même témoin, la randomisation indépendante limite ce biais à 0,001027. Le profil de gain et l’état doivent être fixés avant le choix de phase.

Les [limites physiques](filter_limits.json) distinguent la marge suffisante et une obstruction sous dissipation locale. Pour le préfixe de 330 ns étudié, si 8γ+4κ atteint 0,128 par microseconde, au moins une des deux superpositions de signe opposé subit plus de 0,02049 de biais pour toute lecture ultérieure par événement. Cette obstruction dépend du préfixe et du modèle. La calibration réelle, la préparation continue et la mémoire du filtre sont ouvertes. Aucune exécution QPU.

La [preuve écrite](../../phase11/COMPLEX.md) caractérise les menus équatoriaux incomplets par des disques complexes et les bases produits minimales par une condition additive. Il faut n+1 bases au total pour la fidélité à phase fixée et n+2 pour la phase optimisée, sur états arbitraires à probabilités exactes. Avec populations uniformes connues, K=n+1 bases produits supplémentaires fixes et erreur en variation totale ε par base, le risque minimax absolu vaut min(2⁻ⁿ⁻¹, 2ε/[K sin(π/(2K))]). Le résultat couvre les axes inclinés concurrents. Le balayage régulier est optimal. À sept sites la norme de décodage de l’arc court vaut 986,97 contre 0,641. Il s’agit du régime avant saturation. [Contrôles numériques](complex.json) sur menus arbitraires, matrices positives et programmes linéaires. Priorité scientifique non établie.

## Preuves et reproductibilité

[RandomReadout.lean](../../formal/RandomReadout.lean) vérifie la correction du détecteur sur registres arbitraires, les mélanges à largeur commune et l’agrégation des résidus. [SevenLower.lean](../../formal/SevenLower.lean) transporte l’arbre d’une branche positive vers un résidu comprimé et exclut R(7,0) à profondeur cinq et 28+7b+1=2ʰ à profondeur h. Le sens constructif complet à sept, les matrices, le filtre et les probabilités de concentration sont hors de ces preuves.

La [politique à 34](b34.json) atteint la largeur 185 362 après 614,8 secondes en reprenant les plans précédents et en sautant le premier choix à la racine. Elle comporte 274 909 décisions pour 275 478 états visités. Deux rejeux indépendants emploient les règles terminales des phases précédentes. Le doublement de la largeur à 33 étend la plage exacte à 262 140 sites. Aucune preuve d’égalité universelle.

Reproduction depuis la racine avec [versions physiques](packages.txt), [versions Aer séparées](environment.txt), le [workflow](../../.github/workflows/phase11.yml) et les notes par expérience. Le vérificateur de dépôt protège la structure, pas la validité scientifique.

    python scripts/check.py
    OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=4 python -m unittest discover -s phase11
    python -m phase11.frontier /tmp/b34.gz 1 34
    python -m phase10.recheck runs/20261225-phase-x/b*.gz runs/20261225-phase-xi/b*.gz
    python -m phase11.noise --native

Prochaine étape, intégrer la préparation et la mémoire du filtre, puis tester le diagnostic autonome de perte de pouvoir discriminant sur des chaînes complètes sous garde externe. C23 réservé.

La recherche exploratoire à profondeur 35 a expiré après 710 secondes, sans conclusion sur les largeurs 262 141 et 262 142.
