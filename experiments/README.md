# Applied AI Lab

Quand une question porte sur deux sujets de la veille, retrouve-t-on les deux notices et les passages qui justifient la réponse ? Les deux expériences utilisent les mêmes **24 questions sur 15 notices**. Le premier test classe les documents entiers. Le second cherche un extrait complet parmi trois passages.

**Instantané au 23 décembre 2026** · Neuf notices du [21 décembre](../digests/2026/12/2026-12-21.md), un dossier de migration du [22 décembre](../digests/2026/12/2026-12-22.md) et cinq notices du [23 décembre](../digests/2026/12/2026-12-23.md). Le [corpus](corpus.json) conserve les titres, extraits, dates des éditions et 17 URL de référence. Les textes indexés proviennent des synthèses et des pistes de test publiées dans le dépôt. Les articles externes ne sont pas téléchargés.

Les [questions en langage naturel](questions.json) ont été rédigées avec Codex à partir de ces éditions. Neuf nécessitent deux notices. Les 33 extraits attendus sont recopiés à l’identique. Le contrôle de provenance vérifie hors ligne la présence de chaque URL et de chaque paragraphe sous le bon titre, puis de chaque extrait dans la notice concernée. Il ne vérifie ni la disponibilité des sites ni les affirmations des sources.

### Accès aux sources

Lors du contrôle complémentaire du 24 décembre 2026, les titres et sujets de 13 des 17 URL ont pu être consultés directement. L’outil de lecture n’a pas pu ouvrir trois liens Reuters et un lien du *Financial Times*. Les URL d’origine restent dans le corpus afin de conserver la provenance des notices.

- Les dépêches Reuters sont également consultables via Investing.com sur [les restrictions envisagées pour les puces](https://www.investing.com/news/stock-market-news/explainerhow-a-new-us-bill-aims-to-limit-chip-access-for-chinas-ai-giants-5097739), [la signature présidentielle](https://www.investing.com/news/stock-market-news/trump-says-well-see-when-asked-if-he-will-sign-ai-chips-export-control-bill-5101530) et [l’évaluation de METR](https://www.investing.com/news/stock-market-news/anthropic-ai-agents-lied-cheated-more-than-company-knew-independent-evaluator-says-5100849). La première mentionne déjà le vote du Congrès. La question 16 compare les deux éditions sur les puces sans supposer que le vote a eu lieu entre elles.
- Le [communiqué de PJM du 22 décembre](https://www.pjm.com/-/media/DotCom/about-pjm/newsroom/2026-releases/20261222-pjm-capacity-auction-underscores-urgent-need-for-new-electricity-supply) indique 1 344 MW de capacité nouvelle ou augmentée, ce qui correspond aux 1,3 GW de la synthèse.

Ces recoupements restent hors de l’index. Les recommandations de tests proposées dans les bulletins relèvent de la rédaction.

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

## Renouveler le corpus

L’arrivée d’un nouveau bulletin ne modifie pas l’échantillon. Les publications quotidiennes réutilisent les mesures versionnées, ce qui permet de comparer les méthodes sur les mêmes questions.

1. Dans une révision dédiée, choisir des notices dont la date, le titre, le texte et les liens HTTPS sont clairement attribués. Dans `corpus.json`, reprendre un fragment distinctif du titre, les URL de la rubrique et les paragraphes sans les préfixes Markdown. Exclure les imports incomplets, les doublons et les liens invalides.
2. Compléter `questions.json` avec des formulations différentes des titres et des extraits strictement recopiés. Inclure des questions à plusieurs notices, faire relire les annotations et fixer le nouveau périmètre dans `test_labs.py` avant de mesurer.
3. Exécuter `python3.12 experiments/run_labs.py`, les deux contrôles indiqués ci-dessus, puis la régénération des graphiques. Revoir les analyses et dater le nouvel instantané dans la même révision. Pour comparer deux méthodes, les rejouer sur la même édition du corpus.
