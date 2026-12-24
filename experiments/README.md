# Applied AI Lab

Comment choisir les documents à transmettre à un assistant métier ? Deux essais comparent la recherche de la bonne fiche puis la récupération du passage qui justifie la réponse. Le [corpus](corpus.json) et les [questions annotées](questions.json) sont fictifs. Les résultats décrivent ce jeu de test uniquement.

## [LAB-01 · Recherche documentaire](001-hybrid-retrieval/README.md)

![Comparaison du rappel, du MRR et du nDCG pour les quatre méthodes](../assets/lab-01.svg)

[Protocole, analyse d’une erreur et résultats au format texte](001-hybrid-retrieval/README.md#résultats) · [Mesures JSON](001-hybrid-retrieval/results/metrics.json)

## [LAB-02 · Découpage des documents](002-chunking-strategies/README.md)

![Comparaison de la couverture des preuves et du volume de l’index](../assets/lab-02.svg)

[Protocole et résultats au format texte](002-chunking-strategies/README.md) · [Mesures JSON](002-chunking-strategies/results/metrics.json)

## Reproduire hors ligne

Depuis la racine du dépôt, avec Python 3.12, sans clé ni bibliothèque externe pour les expériences.

```sh
python3.12 experiments/run_labs.py --check
python3.12 -m unittest experiments.test_labs
```

La première commande recalcule les classements et compare les mesures aux fichiers publiés. La seconde contrôle entre autres les annotations, les rangs et les frontières de passages. Pour modifier le protocole, lancer la première commande sans `--check`, vérifier les écarts, mettre à jour les analyses puis [régénérer les graphiques](../docs/daily.md#applied-ai-lab).

Les [classements de la veille](../README.md#classements-ia) reposent sur des études externes. Ces expériences locales ont leur propre corpus et ne modifient pas ces classements. [Modèle pour une nouvelle expérience](_TEMPLATE.md)
