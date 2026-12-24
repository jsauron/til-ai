# LAB-02 · Peut-on retrouver la notice tout en perdant la preuve ?

Qui décide quand une IA aide à rédiger un jugement ? Dans le [bulletin du 23 décembre](../../digests/2026/12/2026-12-23.md), la notice sur Grenoble donne la réponse. La première fenêtre de 32 mots s’arrête à « Le magistrat garde la ». La suivante commence par « responsabilité de la décision ». Retrouver la notice ne garantit donc pas que le lecteur recevra la phrase entière.

**Hypothèse** · Un chevauchement ou un découpage par paragraphe pourrait conserver plus souvent la preuve complète dans un seul passage.

## Reproduire

Depuis la racine, avec Python 3.12 ou ultérieur sur CPU. Le [script](../run_labs.py) fonctionne hors ligne sans paquet externe.

```sh
python3.12 experiments/run_labs.py --check
python3.12 -m unittest experiments.test_labs
```

Omettre `--check` pour réécrire les mesures des deux études. Le [corpus](../corpus.json) et les [questions avec extraits justificatifs](../questions.json) sont ceux de [LAB-01](../001-hybrid-retrieval/README.md). L’[instantané du 23 décembre 2026](../README.md) comprend 15 notices de la veille, 24 questions et 33 extraits de référence.

## Isoler le découpage

Chaque stratégie découpe indépendamment chaque notice et reconstruit son propre index BM25, avec les mêmes paramètres qu’en LAB-01.

- **Fenêtres fixes** de 32 mots, sans répétition.
- **Chevauchement** de 10 mots entre deux fenêtres de 32 mots, avec un pas de 22.
- **Paragraphes** et titres conservés séparément, chacun plafonné à 32 mots par passage.

Chaque question reçoit au plus trois passages. Si deux passages proviennent de la même notice, ils occupent deux places et cette notice ne compte qu’une fois pour le rappel et le gain de classement.

La **couverture** mesure la fraction des extraits attendus entièrement présents dans au moins un des trois passages de la bonne notice. La recherche de l’extrait ignore la casse et la ponctuation, conserve l’ordre des mots et refuse de recoller des fragments. Une question à deux preuves peut donc obtenir 0 %, 50 % ou 100 %. Les 24 questions ont le même poids.

## Résultats

| Découpage | Rappel des notices@3 | Couverture des preuves@3 | Passages | Mots à indexer |
|---|---:|---:|---:|---:|
| Fenêtres fixes | 89,58 % | 47,92 % | 42 | 1 053 |
| Chevauchement | 91,67 % | 60,42 % | 46 | 1 363 |
| Paragraphes | 93,75 % | 56,25 % | 61 | 1 053 |

[Mesures détaillées, MRR et nDCG compris](results/metrics.json). Les volumes comptent les séquences alphanumériques du tokenizer local avant retrait des mots vides, répétitions incluses. Le nombre de mots et le nombre de passages donnent deux indications de charge. Ils ne permettent pas de déduire une facture d’API, une consommation mémoire ou une latence.

## Décision et limites

Le chevauchement augmente la couverture de **12,50 points** par rapport aux fenêtres fixes. Il faut traiter **310 mots supplémentaires**, soit **29,4 %** de plus. Dans l’exemple de Grenoble, la deuxième fenêtre chevauchante arrive au deuxième rang avec la phrase complète. Le rappel des notices augmente aussi de 2,08 points.

**Essayer le chevauchement lorsqu’un passage isolé doit suffire au lecteur.** Pour retrouver le plus de notices différentes, les paragraphes donnent le meilleur rappel sur cet échantillon. Trois paragraphes et trois fenêtres de 32 mots ne représentent pas le même volume de contexte. Tester la stabilité des conclusions à longueur totale constante et sur d’autres bulletins.
