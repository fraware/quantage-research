# Phase I — chaîne locale de mesure

Cette qualification relie un calendrier de préparation connu, une séquence Pulser sérialisée, les comptes reçus par le callback natif et la valeur exacte de chaque observable prise en charge. La prescription est fixée dans le code. Aucune question en langage naturel, exécution de candidat, calibration ou soumission matérielle.

## Domaine

Pour chaque taille n de 1 à 4, les sites sont les n premiers noms de z, a, y, b. Les positions restent attachées aux noms, séparées de 100 µm. Chaque permutation du registre reçoit les 2^n préparations. Les bits du masque sélectionnent les sites dans l'ordre des noms initiaux. Une impulsion locale de 100 ns à 10π rad/µs par cible réalise une rotation π idéale. Pour le masque vide, une impulsion d'amplitude nulle conserve une durée non nulle. Le dispositif est MockDevice et le backend est QutipBackendV2 sans bruit. Ce profil local de diagnostic est distinct du profil global AnalogDevice de RYD-IDEAL-1.

| Sites | Ordres | Histogrammes | Estimations par histogramme | Comparaisons |
|---|---:|---:|---:|---:|
| 1 | 1 | 2 | 2 | 4 |
| 2 | 2 | 8 | 4 | 32 |
| 3 | 6 | 48 | 7 | 336 |
| 4 | 24 | 384 | 11 | 4 224 |

Chaque appel reçoit 256 tirs. Le contrôle de préparation exige au moins 244 occurrences de l'état attendu. L'échantillonnage natif n'est pas fixé par une graine. Les comparaisons numériques utilisent tous les comptes effectivement reçus, même les issues minoritaires. La valeur de première position est celle du callback. Densité moyenne, populations nommées et coexcitation de chaque paire non ordonnée sont recalculées sur ces mêmes données. Le verdict de rétention sans scan bruité ne mesure pas la fidélité.

## Reproduction et conservation

La procédure exécutable est dans [lean-check.yml](../.github/workflows/lean-check.yml). Utiliser un dépôt Git propre, Python 3.11, Lean 4.30.0 et le toolkit épinglé par le workflow. L'étape de capture vérifie les empreintes des trois fichiers amont avant exécution. Le second workflow [native-order.yml](../.github/workflows/native-order.yml) conserve les deux configurations QuTiP dans des jobs séparés.

Pour rejouer sans Pulser, compiler les modules Lean dans l'ordre du workflow en conservant leurs .olean dans le même répertoire. Depuis la racine du dépôt correspondant aux sources archivées, avec ce répertoire dans LEAN_PATH et le binaire Lean épinglé dans PATH, extraire l'artefact phase-i-evidence dans evidence puis exécuter :

```bash
(cd evidence && sha256sum -c SHA256SUMS)
python -m qualification.replay evidence/capture.json "$DIGEST_FROM_CI_LOG" replay-local.json
cmp evidence/replay.json replay-local.json
python -m qualification.challenges evidence/capture.json
```

Utiliser le SHA-256 de capture lu séparément dans le journal CI. Le manifeste fourni avec les fichiers ne s'authentifie pas lui-même. L'artefact temporaire contient les spécifications de scan, séquences, comptes, sorties natives, versions, empreintes des sources et couples entrée/résultat. Les lignes de rejeu sont ordonnées par taille, permutation, masque et observable. L'empreinte du rejeu couvre les entrées et les résultats comparés. La conservation GitHub demandée est de 30 jours. Les dépendances transitives sont enregistrées après installation, sans garantie de construction bit à bit.

## Portée de la preuve

Dans [CheckedMeasurement.lean](../formal/CheckedMeasurement.lean), estimate_iff_shots caractérise les réponses acceptées par l'existence de lignes alignées qui se réencodent exactement, de masse positive, sur un registre valide de taille au plus quatre, avec observable valide et résultat identique à la somme normalisée sur tirs développés. Le modèle autorise les lignes dupliquées et les comptes nuls. Le transport de test utilise les noms simples ci-dessus et des comptes naturels. L'égalité porte sur le numérateur et le dénominateur avant réduction.

La preuve commence aux entrées typées. Le transport, l'interpréteur Python, la sérialisation Pulser, la simulation, l'origine des bits et la production des journaux restent dans la base de confiance. Le contrôle du calendrier porte sur ce générateur fixe et ses opérations prises en charge. La correspondance avec Python est testée sur des ensembles finis. Les mutations sont des contrôles de développement et ne mesurent pas la fréquence d'erreurs naturelles.
