# LAB-01 · Une seconde recherche améliore-t-elle les trois premiers résultats ?

Un agent doit retrouver la règle interne qui répond à une demande de déplacement, de formation ou d’achat. Quand la question emploie un autre vocabulaire que la fiche, la recherche lexicale risque de manquer une règle. **Hypothèse** · En fusionnant les rangs d’une recherche lexicale et d’une recherche vectorielle, on devrait augmenter le rappel des documents utiles.

## Reproduire

Depuis la racine, avec Python 3.12 ou ultérieur sur CPU, sans accès réseau, clé ni paquet externe.

```sh
python3.12 experiments/run_labs.py --check
python3.12 -m unittest experiments.test_labs
```

Omettre `--check` pour réécrire les mesures des deux études. Le [script](../run_labs.py) utilise le [corpus](../corpus.json) de 24 fiches fictives et les [24 questions annotées](../questions.json), dont huit exigent deux documents. Chaque association question-document possède un extrait justificatif, soit 32 extraits au total. Les données et les annotations ont été rédigées avec l’aide de Codex. Elles ne décrivent aucune entreprise réelle.

## Comparer quatre classements

Les quatre méthodes classent les fiches entières. Les mots sont mis en minuscules, les accents conservés et les mots vides retirés selon la liste du script. Les identifiants des fiches et les annotations ne participent pas au calcul des scores. Les égalités après arrondi à dix décimales sont départagées par identifiant.

1. **BM25** mesure la correspondance des mots avec une correction de la longueur des documents. Les paramètres sont k₁ = 1,2 et b = 0,75. [Robertson et Zaragoza, 2009](https://www.emerald.com/ftinr/article-abstract/4/1-2/1/1326508/The-Probabilistic-Relevance-Framework-BM25-and)
2. **LSA** apprend douze dimensions sur les seules fiches par décomposition de la matrice TF-IDF normalisée. Les questions sont projetées dans cet espace et comparées par cosinus. Avec 24 documents, ce calcul dense tient sur CPU sans modèle préentraîné. [Deerwester et al., 1990](https://onlinelibrary.wiley.com/doi/abs/10.1002/%28SICI%291097-4571%28199009%2941%3A6%3C391%3A%3AAID-ASI1%3E3.0.CO%3B2-9)
3. **RRF** additionne les contributions 1 / (60 + rang) des deux classements pour les scores positifs. [Cormack, Clarke et Büttcher, 2009](https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf)
4. **Réordonnancement** des huit premiers candidats RRF selon un score heuristique combinant couverture des mots de la requête (50 %), couverture des paires de mots consécutifs (30 %) et score RRF normalisé par le maximum (20 %).

## Résultats

| Méthode | Rappel@3 | MRR@3 | nDCG@3 |
|---|---:|---:|---:|
| BM25 | 95,83 % | 0,875 | 0,896 |
| LSA | 95,83 % | 0,931 | 0,913 |
| RRF | 93,75 % | 0,896 | 0,899 |
| RRF puis réordonnancement | 95,83 % | 0,917 | 0,918 |

[Métriques calculées](results/metrics.json). Chaque question compte autant. Le rappel mesure la part des documents attendus retrouvés. Le MRR moyenne l’inverse du rang du premier résultat pertinent, avec zéro en cas d’absence. Le nDCG compare les gains binaires pondérés par 1 / log₂(rang + 1) au classement idéal. Toutes les mesures s’arrêtent au troisième résultat.

La question sur les plafonds de déplacement domicile-travail exige les fiches taxi et vélo. BM25 retrouve les deux. La fusion RRF fait sortir la fiche vélo des trois premières positions. Le réordonnancement la replace en tête.

## Décision et limites

La fusion seule réduit le rappel de 2,08 points. Réordonner les candidats retrouve le rappel de BM25, avec un meilleur nDCG sur cet échantillon. **Garder BM25 comme référence et vérifier la stabilité des gains de classement sur de nouvelles questions** avant d’ajouter une étape au système.

Le faible volume, les questions conçues à partir des fiches et l’absence de double annotation limitent la portée de la comparaison. Ce test évalue la récupération documentaire sur ce corpus. Il ne mesure ni la fidélité d’une réponse générée ni les performances d’un modèle neuronal d’embeddings.

[Suite · Peut-on retrouver la fiche tout en perdant la preuve ?](../002-chunking-strategies/README.md)
