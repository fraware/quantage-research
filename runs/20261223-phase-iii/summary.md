# P3-01 · Identification et découverte · 23 décembre 2026

[Protocole](protocol.md) figé en 6a1c9eba77bf70a30991b179a0a7f09be56650f0. [Résultats mathématiques](../../phase3/README.md). [Résultats de calcul](audit.json). [Sondes minimales pour les paires](pairs.json).

## Garanties

Pour les conjonctions positives non vides de tous ordres, n préparations pures sont nécessaires et suffisantes pour n ≥ 2. La preuve Lean porte sur les intersections entre support et ensemble des sites à zéro. L'injectivité du codage binaire à longueur fixée et l'impossibilité d'identifier une fonction booléenne arbitraire en omettant une entrée sont également vérifiées. Les [neuf déclarations](../../formal/ProbeDesign.lean) ont passé le [contrôle sans axiomes](https://github.com/fraware/quantage-research/actions/runs/51360673100). Les premiers essais ont échoué sur des lemmes indisponibles ou une dépendance à propext, corrigés par construction explicite et élimination directe des égalités impossibles.

La masse minimale 2^n−1 pour un histogramme entier unique, la distinction de la densité et le résultat de dimension pour les sommes signées sont des arguments écrits. La recherche par lignes pour d=2 est restée ouverte de 7 à 12 sites au budget prévu. Une recherche supplémentaire par colonnes, après cette observation, clôt ces tailles par énumération. Les 78 observables de douze sites demandent exactement huit préparations. Les preuves de minimalité par énumération dépendent du code. Pas de revendication d'originalité.

## Décisions avant ouverture

Le moteur a été figé en a1b73a76c8ed95da9da08d7d43736c576134d213. Un autre agent a généré douze tables de développement avec étiquettes séparées. [Décisions](decisions.json) figées en a1d96470f357a4b9760984f171a294f1a0c43fa9 avant lecture des étiquettes engagées par empreinte. L'interface offre au moteur deux fonctions de valeur. Il privilégie les contrastes avec l'état de référence vide, puis le faible poids. Il ne voit pas les correctifs. Les tables existent sur la même machine. Ni garde externe, ni séparation de sécurité, ni découverte à partir du texte source. Un autre agent a vérifié les témoins et les comptes.

| Méthode | Erreurs trouvées sur 4 | Alertes sur 4 corrects | Divergences sur 4 ambigus | Indécis sur 12 | Appels candidat / référence | CPU ms |
|---|---:|---:|---:|---:|---:|---:|
| Extrêmes | 1 | 0 | 1 | 10 | 23 / 23 | 0,073 |
| Poids croissant | 0 | 0 | 1 | 11 | 89 / 89 | 0,242 |
| Ordre entier tronqué | 1 | 0 | 1 | 10 | 89 / 89 | 0,092 |
| Contraste automatique | 2 | 0 | 1 | 9 | 86 / 1 312 | 4,118 |

Les quatre cas corrects restent indécis dans tous les bras. Aucun gain de conservation démontré. Les deux erreurs manquées par le moteur concernent la dernière liaison d'une chaîne et une confusion entre exactement deux et au moins deux excitations. Pour les dossiers ambigus, une divergence contre une lecture plausible ne constitue pas un verdict. L'algorithme lit la référence entière. Une mesure unique sur des tables en mémoire exclut la construction des tables, la simulation et les coûts humains. Les temps sont descriptifs. Aucun expert humain n'a été chronométré.

Sur la calibration historique Qiskit, le masque entier 4 est 001 dans l'ordre des fils. Le moteur et la règle ciblée le trouvent tous deux au premier appel candidat, avec respectivement huit et une lectures de la référence. La règle ciblée connaît la structure du circuit. La correction est conforme sur les huit entrées. Le rejeu des corrections amont reste celui de P2-HIST-01. Aucune réparation n'a été attribuée au moteur.

Cette campagne de développement est close. La qualification externe est bloquée en l'absence de dépositaire et de dossiers indépendants. Le [module de collecte](../../phase3/CUSTODY.md) est testé sur des données synthétiques. Il ne garantit pas les identités réelles. Toute comparaison humaine exige un mandat distinct, des experts comparables et des juges aveugles. Aucun dossier exposé ici ne peut servir de test inédit. Aucun accès aux données réservées ni dépense externe.
