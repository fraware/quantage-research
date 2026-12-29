# P2-HIST-01 · Deux corrections historiques de mesure

**Décision.** Les deux défaillances silencieuses se reproduisent. Un contrôle de structure laisse passer les deux. Une revue ciblée du domaine et les contrôles sémantiques les détectent tous deux. Aucune supériorité sur la revue ciblée n'est établie. Ces exemples publics déjà corrigés ne mesurent ni la fréquence des erreurs naturelles, ni l'efficacité sur les sorties d'un agent.

## Origine et séparation des rôles

La sélection raisonnée a précédé la synthèse de sondes. [Protocole](protocol.md) et contrat figés en 963edaebb63fd9e88d900c7c37864858c574f0c4. Décisions Pulser figées en 1074bef48f7261bada0539ec6e2758ccf55aa838. Les auteurs amont ont fourni les implémentations. Trois agents distincts ont préparé le contrat, la référence combinatoire et la décision Pulser avant collecte. La décision Qiskit repose sur la spécification de circuit gelée et la simulation du circuit original. Une vérification séparée a recalculé les valeurs à partir des traces avant lecture du rapport. Les rôles partagent un contexte de recherche et les incidents étaient publics. Il ne s'agit pas d'une garde externe, d'une revue humaine ou d'une première exposition aveugle.

[Collecte initiale](https://github.com/fraware/quantage-research/actions/runs/51293967272) sur 2ae1cf3de0dfc1e4748ee08eb235cbef1d9492be, tête 6914c4e940b7bca128abfff36b9141e9cc7969c9. Archive 17646505976, SHA-256 5160564e1dd3521bfbe605b062d0c4e6a98f12210c94875dbb1d94b295b079bf. Les [données brutes](raw/) incluent les appels de mesure et les temps. [Rapport](raw/report.json) calculé ensuite hors du runner. Le contrôle automatisé suivant réexécute les programmes et compare toutes les sorties, sans remplacer la première mesure en cas de divergence.

## Échantillonnage Pulser

[Incident 1178](https://github.com/pasqal-io/Pulser/issues/1178), [correction 1179](https://github.com/pasqal-io/Pulser/pull/1179). Deux arbres source Pulser différents, b2452e8b9be9c809820c75a8436a8b0d6b1b6a60 et 03458f54d67d189f8f06217510838ad9c171d981. Le code importé est vérifié par son identifiant de blob. Les paquets Pulser 1.9.0 de l'environnement servent au contrôle natif séparé. La version installée seule ne décrit pas l'implémentation historique. Le correctif fusionné tire les indices directement dans la distribution normalisée. La description initiale de la PR évoquant simplement un autre seuil est dépassée.

Sur huit sites indépendants de probabilité 0,1, une chaîne à trois excitations a une masse de 0,00059049. Toutes les chaînes de poids supérieur ou égal à trois sont éliminées par l'ancien seuil de 0,001 pour un tir. Ensemble elles représentent 0,03809179. La perte est systématique même si la somme des comptes reste correcte.

| Test | Avant | Après |
|---|---:|---:|
| Événement de poids ≥ 3, 2 000 appels unitaires | 0 | 95 |
| Même événement, lot de 2 000 tirs | 95 | 95 |
| Dix sites uniformes, un tir | IndexError | 1 tir valide |
| Dix sites uniformes, deux tirs | 2 tirs valides | 2 tirs valides |

L'écart corrigé de 0,00940821 respecte le seuil de 0,02. Le partage de graine interdit de compter les lots comme répétitions indépendantes. Le contrôle à dix sites vérifie seulement la totalité et le format. L'exception était déjà observable sans contrôle sémantique.

## Identité de la mesure Qiskit

[Incident 16874](https://github.com/Qiskit/qiskit/issues/16874), [correction 16920](https://github.com/Qiskit/qiskit/pull/16920). Qiskit 2.5.2 puis remplacement de la seule passe par celle de 65bd52bbbe826e2f751d88b9d5a70db8aa7b085a sur le même moteur. Les chaînes de préparation sont écrites dans l'ordre des fils (libre, q0, q1). Le circuit échange q0 et q1 puis lit q0. La construction déterministe de la mesure sans échange doit donc lire q1.

L'ancienne passe lit q0 après suppression de l'échange. Les deux extrêmes 000 et 111 masquent ce défaut. La première préparation discriminante minimale est 001. Le circuit source donne 1 sur 1 024 tirs, l'ancienne passe 0 sur 1 024 et la nouvelle 1 sur 1 024. Les quatre entrées 001, 010, 101 et 110 sont corrigées, les quatre autres préservées. La sonde a été retrouvée sur la table déjà exécutée, sans gain mesuré du nombre d'appels. Elle reproduit le cas public.

## Comparaisons et coûts

- Exécution native. Le runner Pasqal épinglé à ee644ccf3cd2d854a354695291efc5228b4b4ccb retrouve 256 fois 10 puis 256 fois 01 pour la même cible z. Il contrôle la chaîne locale. Il n'exécute pas la passe Qiskit et son NO-GO sans bruit ne juge pas la fidélité. Pour les deux incidents on utilise les bibliothèques directement concernées.
- Format. Les comptes silencieusement erronés passent les contrôles de largeur, alphabet et masse. Les contrôles 000 et 111 passent aussi.
- Revue experte simulée. La cohérence lot/appels unitaires et la propagation de la cible à travers SWAP détectent les deux défauts. Ces règles ont été choisies en connaissance du problème.
- Construction déterministe. Une somme binomiale exacte remplace l'échantillonnage pour la probabilité idéale. Une lecture du troisième fil remplace SWAP puis lecture du deuxième. Ces solutions étroites ont également raison.
- Sur les trois obligations Pulser, deux corrections et une préservation. Sur les huit entrées Qiskit, quatre corrections et quatre préservations. Aucun recul observé sur ces contrôles. Les réparations sont celles des mainteneurs. Les contrôles auraient bloqué les deux sorties silencieuses examinées, sans mesure de prévention en production.
- Mesure initiale en millisecondes (mur/CPU du processus). Pulser unitaire 310,94/310,92 avant et 60,87/60,86 après. Lot 1,45/1,45 puis 0,64/0,64. Huit circuits optimisés 7,53/7,54 puis 7,07/7,08. Analyse séparée 12,90/12,89 sur une autre machine. Un chronométrage par configuration, avec préparation et conversion, sans installation ni revue. Pas de conclusion de vitesse. Aucun temps humain observé, aucun coût QPU ou inférence payante.

## Sondes exactes

Pour n de 2 à 4, préparer successivement tous les sites sauf un. Les populations ont un seul zéro, les coexcitations deux et la densité vaut (n−1)/n. Chaque signature est distincte. Les n(n+1)/2 observables binaires exigent plus de 2^(n−1) signatures pour ces trois tailles. Il faut donc au moins n préparations binaires non adaptatives, et n suffisent. Pour n=1, densité et population coïncident. La recherche exhaustive vérifie ces optima sur 33 ordres. La conclusion ne s'étend pas sans preuve aux tailles supérieures.

On peut aussi interroger un estimateur exact une seule fois avec les multiplicités 1, 2, 4, 8 tronquées à n préparations. Pour la masse M=2^n−1, le complément M(1−valeur) est une puissance de deux pour une population, une somme de deux puissances distinctes pour une paire et M/n, non entier ici, pour la densité. La séparation est exacte sur cette classe promise. Il s'agit d'un histogramme construit, pas d'un tir physique. Un callback arbitraire peut imiter toute suite finie. [QDoctor](https://conf.researchr.org/details/ase-2026/ase-2026-research-track/192/QDoctor-Probe-Based-Testing-for-Quantum-Programs) traite déjà la synthèse de sondes quantiques. Aucune revendication générale d'originalité.

## Reproduction et suite

Depuis la racine, exécuter `python -m unittest discover -s phase2`, puis `(cd runs/20261223-phase-ii-history/raw && sha256sum -c SHA256SUMS)`. Pour recalculer, copier raw dans un répertoire temporaire et utiliser `python -m phase2.evaluate CHEMIN_DE_LA_COPIE`. La [CI](../../.github/workflows/history.yml) décrit la collecte isolée. Les traces figées sont des données de développement.

Avant toute conclusion sur l'utilité, un dépositaire extérieur doit choisir des familles inédites et garder les corrections cachées. Figer les systèmes et leurs budgets, répartir les dossiers entre experts indépendants sans seconde exposition, horodater ouverture, diagnostic, correction et validation, enregistrer abstentions, faux positifs, tentatives ratées et coût de configuration. Deux juges ignorants du bras doivent arbitrer la décision et la conformité à la demande. Aucune levée du blocage C23.
