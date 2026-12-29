# P4-01 · 23 décembre 2026

Le [protocole](protocol.md) d5779a8 porte sur la capacité à conclure sous hypothèses. Le choix de creuser le cas (12,3) et la décomposition par type de décision sont exploratoires. [Démonstrations](../../phase4/README.md), [bornes calculées](higher.json), [audit](audit.json).

## Journal de vérification

Le moteur 7d64421ee206aa4226f57e682494ba6d2a42f185 précède les 28 cas internes produits par un autre agent. Les masques sont accessibles au banc de construction, seules les réponses sont transmises à la politique. Les [décisions](decisions.json) et l'[engagement](commitment.txt) ont été déposés en 07c9eb4e82b6b2d025a9bf4c1beffebb7e6809c4 avant dépouillement. Un autre agent a contrôlé les 120 traces et les deux exclusions par étoiles. Les douze tables générales de phase III étaient déjà connues. Aucune isolation de sécurité ni garde externe. Les fichiers d'entrée font foi pour la reproduction.

| Série et méthode | Défauts détectés | Accords certifiés sous promesse | Divergences ambiguës | Appels | CPU ms | Temps écoulé ms |
|---|---:|---:|---:|---:|---:|---:|
| Conjonctions, adaptatif | 12/12 | 12/12 | 4/4 | 208 | 155,20 | 155,35 |
| Conjonctions, fixe | 12/12 | 12/12 | 4/4 | 216 | 125,92 | 126,23 |
| Conjonctions, énumération | 3/12 | 5/12 | 2/4 | 364 | 132,16 | 132,20 |
| Général, adaptatif | 2/4 | 0/4 | 1/4 | 158 | 3,81 | 3,81 |
| Général, énumération | 1/4 | 0/4 | 1/4 | 178 | 2,33 | 2,33 |
| Général, poids croissant | 0/4 | 0/4 | 1/4 | 178 | 2,31 | 2,31 |

Les autres réponses sont indécises. Aucune fausse alerte sur les cas corrects. Une divergence dans un cas ambigu ne tranche pas le contrat scientifique. Seize appels au total par cas et méthode, deux par entrée. Le fixe détecte les défauts en 42 appels contre 60. L'adaptatif conclut sur les cas corrects en 134 contre 154. Six des huit appels économisés concernent les ambiguïtés. Une passe chronométrée, ordre fixe, cache vidé, initialisation des partitions même pour les contrôles, construction préalable des plans et tri exclus. Aucune inférence de supériorité. Aucune réparation ni mesure de gain humain. La compétition externe reste bloquée.

Lean 4.30.0 a vérifié la borne de masse et la correction du vérificateur sans axiomes, et l'instance à trois sites avec propext ([exécution](https://github.com/fraware/quantage-research/actions/runs/51366053439)). Une première preuve de masse utilisait des axiomes standard. La réécriture constructive a exigé une correction de réduction des bits. Les exclusions à douze sites restent tributaires des calculs de phase III. Les bornes de bruit supposent une préparation et un biais maîtrisés. Aucun essai QPU. Aucune priorité bibliographique revendiquée.

Reproduction déterministe, Python 3.12.16 à la collecte, sans tirage dans le moteur. Les durées originales sont conservées lors de l'audit. Exécuter depuis la racine.

    python -m unittest discover -s phase4
    python -m phase4.trial /tmp/new-decisions.json
    python -m phase4.audit
    python -m phase4.higher
    lake env lean -DwarningAsError=true formal/HistogramMass.lean
    lake env lean -DwarningAsError=true formal/SearchCertificate.lean

## Analyse complémentaire après calibration

La commande `python -m phase4.depth` vérifie les 364 chemins d’accord de un à douze sites et la borne récursive sur les branches positives. Les [profondeurs](depth.json) sont optimales dans le modèle déterministe apparié sans erreur. À douze sites, sept questions adaptatives suffisent au pire, contre huit fixes. Le résultat ne prédit pas le coût moyen des divergences. [Argument et hypothèses](../../phase4/README.md#optimal-adaptive-depth-through-twelve-sites).
