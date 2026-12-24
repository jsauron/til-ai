# LAB-01 · Une seconde recherche améliore-t-elle les trois premiers résultats ?

Une lectrice veut comparer la taille des jeux d’essai sur les assistants vocaux et le diagnostic des erreurs d’agents. Peut-elle retrouver les deux notices dans les trois premiers résultats sans en connaître les titres ? **Hypothèse** · Fusionner les rangs d’une recherche lexicale et d’une recherche vectorielle augmente le rappel des documents utiles.

## Reproduire

Depuis la racine, avec Python 3.12 ou ultérieur sur CPU, sans accès réseau, clé ni paquet externe.

```sh
python3.12 experiments/run_labs.py --check
python3.12 -m unittest experiments.test_labs
```

Omettre `--check` pour réécrire les mesures des deux études. Le [script](../run_labs.py) utilise les [15 notices de la veille du 21 au 23 décembre 2026](../corpus.json) et les [24 questions annotées](../questions.json), dont neuf exigent deux documents. [Origine et contrôle des 33 extraits](../README.md).

## Comparer quatre classements

Les quatre méthodes classent les notices entières, titre compris. Les mots sont mis en minuscules, les accents conservés et les mots vides retirés selon la liste du script. Les identifiants des notices et les annotations ne participent pas au calcul des scores. Les égalités après arrondi à dix décimales sont départagées par identifiant.

1. **BM25** mesure la correspondance des mots avec une correction de la longueur des documents. Les paramètres sont k₁ = 1,2 et b = 0,75. [Robertson et Zaragoza, 2009](https://www.emerald.com/ftinr/article-abstract/4/1-2/1/1326508/The-Probabilistic-Relevance-Framework-BM25-and)
2. **LSA** apprend douze dimensions sur les seules notices par décomposition de la matrice TF-IDF normalisée. Les questions sont projetées dans cet espace et comparées par cosinus. Avec 15 documents, ce calcul dense tient sur CPU sans modèle préentraîné. [Deerwester et al., 1990](https://onlinelibrary.wiley.com/doi/abs/10.1002/%28SICI%291097-4571%28199009%2941%3A6%3C391%3A%3AAID-ASI1%3E3.0.CO%3B2-9)
3. **RRF** additionne les contributions 1 / (60 + rang) des deux classements pour les scores positifs. [Cormack, Clarke et Büttcher, 2009](https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf)
4. **Réordonnancement** des huit premiers candidats RRF selon un score heuristique combinant couverture des mots de la requête (50 %), couverture des paires de mots consécutifs (30 %) et score RRF normalisé par le maximum (20 %).

## Résultats

| Méthode | Rappel@3 | MRR@3 | nDCG@3 |
|---|---:|---:|---:|
| BM25 | 95,83 % | 0,958 | 0,937 |
| LSA | 97,92 % | 0,938 | 0,934 |
| RRF | 97,92 % | 0,938 | 0,940 |
| RRF puis réordonnancement | 95,83 % | 0,958 | 0,937 |

[Métriques calculées](results/metrics.json). Chaque question compte autant. Le rappel mesure la part des documents attendus retrouvés. Le MRR moyenne l’inverse du rang du premier résultat pertinent, avec zéro en cas d’absence. Le nDCG compare les gains binaires pondérés par 1 / log₂(rang + 1) au classement idéal. Toutes les mesures s’arrêtent au troisième résultat.

Pour la [question 23](../questions.json), les deux notices du [21 décembre](../../digests/2026/12/2026-12-21.md) décrivent respectivement 1 092 appels et 339 paires de traces. BM25 retrouve les traces, mais manque AICC Bench. La fusion place les deux bonnes notices aux rangs 2 et 3. Le réordonnancement fait sortir AICC Bench des trois premiers résultats.

## Décision et limites

La fusion gagne **2,08 points de rappel** par rapport à BM25. Cet écart tient à une seule notice supplémentaire sur une question double. Le premier résultat pertinent arrive en moyenne moins bien classé, comme l’indique le MRR. Le réordonnancement annule le gain de rappel.

**Garder BM25 comme référence** et confronter la fusion à davantage de questions inédites avant d’ajouter une étape. Le très petit corpus, la présence de noms propres dans certaines requêtes et l’absence de double annotation limitent la portée des résultats. Le test évalue le classement de synthèses. Il ne mesure ni la fidélité d’une réponse générée ni les performances d’un modèle neuronal d’embeddings.

[Suite · Peut-on retrouver la notice tout en perdant la preuve ?](../002-chunking-strategies/README.md)
