# LAB-02 · Peut-on retrouver la fiche tout en perdant la preuve ?

Pour autoriser un billet de première classe, la fiche exige à la fois une durée minimale et l’accord du responsable. Une fenêtre de 32 mots s’arrête juste après « trajet direct ». Le moteur peut donc remonter la bonne fiche sans donner au lecteur les conditions applicables.

**Hypothèse** · Un chevauchement ou un découpage par paragraphe pourrait conserver plus souvent la preuve complète dans un seul passage.

## Reproduire

Depuis la racine, avec Python 3.12 ou ultérieur sur CPU. Le [script](../run_labs.py) fonctionne hors ligne sans paquet externe.

```sh
python3.12 experiments/run_labs.py --check
python3.12 -m unittest experiments.test_labs
```

Omettre `--check` pour réécrire les mesures des deux études. Le [corpus](../corpus.json) et les [questions avec extraits justificatifs](../questions.json) sont ceux de [LAB-01](../001-hybrid-retrieval/README.md). Les 24 fiches et 24 questions sont fictives et ont été rédigées avec l’aide de Codex.

## Isoler le découpage

Chaque stratégie découpe indépendamment chaque fiche et reconstruit son propre index BM25, avec les mêmes paramètres qu’en LAB-01.

- **Fenêtres fixes** de 32 mots, sans répétition.
- **Chevauchement** de 10 mots entre deux fenêtres de 32 mots, avec un pas de 22.
- **Paragraphes** conservés séparément, chacun plafonné à 32 mots par passage.

Chaque question reçoit au plus trois passages. Si deux passages proviennent de la même fiche, ils occupent deux places et cette fiche ne compte qu’une fois pour le rappel et le gain de classement.

La **couverture** mesure la fraction des extraits attendus entièrement présents dans au moins un des trois passages de la bonne fiche. La recherche de l’extrait ignore la casse et la ponctuation, conserve l’ordre des mots et refuse de recoller des fragments. Une question à deux preuves peut donc obtenir 0 %, 50 % ou 100 %. Les 24 questions ont le même poids.

## Résultats

| Découpage | Rappel des fiches@3 | Couverture des preuves@3 | Passages | Mots à indexer |
|---|---:|---:|---:|---:|
| Fenêtres fixes | 95,83 % | 68,75 % | 48 | 1 243 |
| Chevauchement | 95,83 % | 83,33 % | 52 | 1 523 |
| Paragraphes | 89,58 % | 72,92 % | 72 | 1 243 |

[Mesures détaillées, MRR et nDCG compris](results/metrics.json). Les volumes comptent les séquences alphanumériques du tokenizer local avant retrait des mots vides, répétitions incluses. Le nombre de mots et le nombre de passages donnent deux indications de charge. Ils ne permettent pas de déduire une facture d’API, une consommation mémoire ou une latence.

## Décision et limites

À rappel identique, le chevauchement augmente la couverture de **14,58 points** par rapport aux fenêtres fixes. Il faut traiter **280 mots supplémentaires**, soit **22,5 %** de plus. La deuxième fenêtre du document sur le train conserve toutes les conditions de réservation en première classe.

**Privilégier le chevauchement sur ce corpus quand une preuve doit tenir dans un seul passage.** Vérifier ensuite ce choix à budget de contexte constant. Trois paragraphes courts et trois fenêtres de 32 mots n’offrent pas nécessairement autant de texte au lecteur. Les résultats dépendent aussi de la longueur des preuves, de la rédaction des fiches et de la fréquence des termes après redécoupage.
