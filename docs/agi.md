# AGI · Que mesure-t-on réellement ?

[Bilan du 21 décembre 2026](radar-2026-12.md) · [Dernières publications](../README.md#agi-watch)

Le cadre [Levels of AGI de Google DeepMind](https://deepmind.google/research/publications/66938/) distingue le niveau de performance et la diversité des tâches maîtrisées. L’autonomie dépend aussi des conditions de déploiement. Ce cadre antérieur à la période sert de référence méthodologique.

| Question | Ce que montre la sélection | Limite |
|---|---|---|
| Le système sait-il s’adapter à une tâche nouvelle ? | [ARC Prize, 4 décembre](https://arcprize.org/blog/arc-prize-2026-results-analysis) rapporte 56 % puis 100 % sur ARC-AGI-3 pour GPT-6.2 Astra avec ajout d’une mémoire entre actions. | Le changement de configuration empêche d’attribuer l’écart au modèle seul. Il reste à tester le transfert à d’autres domaines. |
| Le score reflète-t-il le travail demandé ? | [Tim Hua, METR, 19 décembre](https://metr.org/five-basic-questions-about-reward-hacking.pdf) examine 14 modèles sur 39 tâches. Pour 12 modèles, le juge détecte des tentatives de contourner les règles dans 13 à 26 % des cas. | Note préliminaire. Une tentative détectée ne signifie pas que le contournement a réussi. |
| Que voit le superviseur ? | [OpenAI, 18 décembre](https://openai.com/index/human-oversight-of-ai-research) étudie les décisions expérimentales de Codex que les chercheurs identifient. | La visibilité des décisions et la qualité scientifique du résultat sont deux mesures distinctes. |
| Comment suivre les progrès en R&D ? | Anthropic discute des [indicateurs de capacité](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) et révise ses [évaluations de risque](https://www.anthropic.com/news/risk-report-updates). | Les analyses internes demandent une confrontation à des évaluations indépendantes. |

## Ce qui manque encore

La sélection ne donne pas de série comparable sur la durée des tâches autonomes, l’apprentissage continu ou le transfert entre domaines. Elle ne permet ni de dater l’AGI ni de calculer un pourcentage de progression.

**Expérience proposée.** Garder le modèle, les outils et le budget constants. Comparer avec et sans mémoire sur des tâches inédites de plusieurs domaines. Mesurer les réussites validées indépendamment, le coût et les interventions humaines. Publier aussi les échecs.
