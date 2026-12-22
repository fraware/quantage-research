# Phase I — vérification locale de la mesure

Le [mode de reproduction](../qualification/README.md) décrit le contrat, le modèle et les limites. La campagne se limite à l'intégration sur le fork. Elle n'est ni un essai d'agents ni une mesure de conformité matérielle.

## Provenance

- Base 2e12e4331dee99f8be654d7e5917504d85624952, têtes #14 645cb37edb2ad463811bbb4a9832db7e126d5e3c et #15 06eb742233c6b71d7ec0ccd5b5333cd4dee2da06. Intégration 1500a349fd52e2781156302ea884f20ae3ceeee8 avec les deux historiques. [Lean](https://github.com/fraware/quantage-research/actions/runs/51119592879) et [qualification native](https://github.com/fraware/quantage-research/actions/runs/51119592871).
- [Preuve Lean](https://github.com/fraware/quantage-research/actions/runs/51119757605) des deux directions de la correspondance des histogrammes, de l'égalité avec la somme développée et de la caractérisation de l'acceptation. Les quatre déclarations nouvelles ne dépendent d'aucun axiome dans le journal Lean 4.30.0. Les 3 373 tests différentiels antérieurs restent distincts.
- [Premier essai complet interrompu](https://github.com/fraware/quantage-research/actions/runs/51120039116) à deux sites. La durée entière NumPy n'était pas sérialisable directement. Conversion par le protocole entier sans arrondi.
- [Premier rejeu complet](https://github.com/fraware/quantage-research/actions/runs/51120380796/job/157864112372), tête 5114431b8b814c10096b3af8d9ffb6c9badb3aed, fusion de test acc8b4c1d1e3cf7277285e1eec303f2be08e9a70. 442 histogrammes, 4 596 comparaisons exactes, 15 mutations rejetées. Empreinte SHA-256 de capture e631870d1d2eaa95ba6beda2b53119db7c9d8a4683de8a5b1ff4d8cf5cd146f5 et de rejeu d3678608259094ee635450990a4db6cb02a3ff0062ae264bcc0180b353ad436e. Pour ce rejeu historique, utiliser les sources de cette révision. La version suivante fige aussi le descripteur du dispositif observé et le protocole de planification, avec deux mutations additionnelles.

## Décision

Le contrôle local est exécutable. Une preuve sur les entrées typées et des comparaisons sur le simulateur ne démontrent ni la correction générale d'un logiciel tiers ni l'efficacité d'un agent. La vérification utilise plusieurs calculs mais ne constitue pas une revue humaine indépendante. La suite exige toujours une définition des contrôles natifs applicables, des annotations indépendantes, une analyse de puissance et un accord prospectif. C23 reste réservé et C28 clos.

## Contrôle du descripteur

Lors du [premier contrôle de configuration](https://github.com/fraware/quantage-research/actions/runs/51120888031), le rejeu s'est arrêté sur l'empreinte du dispositif. La conversion intermédiaire du journal avait transformé min_atom_distance de 0.0 en 0. La correction recalcule la référence en lisant directement le JSON Pulser du premier rejeu complet avec le même encodeur Python. Le test exige toujours une égalité stricte du descripteur et le rejet d'un niveau de Rydberg modifié.
