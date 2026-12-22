![TIL AI — Jeanne Sauron, veille et carnet de terrain en IA](assets/cover.svg)

[À retenir](#bulletins) · [Modèles et coûts](#modèles-et-coûts) · [AGI](#agi) · [Finetuning](#finetuning) · [RAG](#rag) · [LLM](#llm) · [Top 10](#top-10)

[![Licence du code MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Licence des textes CC BY 4.0](https://img.shields.io/badge/textes-CC%20BY%204.0-blue.svg)](LICENSE-CONTENT.md)
[![Étoiles sur GitHub](https://img.shields.io/github/stars/jsauron/til-ai?label=%C3%A9toiles)](https://github.com/jsauron/til-ai/stargazers)

Je suis **Jeanne Sauron**, ingénieure en solutions d’IA. Je compare les modèles et les méthodes pour décider quoi tester, à quel coût et avec quelles limites.

Codex prépare la veille à 6 h UTC à partir de sources publiques. La publication dépend de l’accès au dépôt. Je rédige moi-même mes notes TIL.

<!-- GENERATED:START -->

## Bulletins

**Dernière édition · [2026-12-22](digests/2026/12/2026-12-22.md)**


Éditions précédentes · [2026-12-21](digests/2026/12/2026-12-21.md)

[Synthèse](docs/brief-2026-12-22.md) · ~1 min &nbsp; / &nbsp; [Bulletin technique](digests/2026/12/2026-12-22.md) · ~2 min &nbsp; / &nbsp; [Analyse approfondie](docs/radar-2026-12.md) · ~14 min

## Modèles et coûts

Tarifs standard en dollars américains · [Historique](data/releves/) · Contrôle du 2026-12-22. Entrée et sortie par million de jetons. Cliquez sur un fournisseur pour vérifier son tarif.

| Fournisseur | Modèle | Entrée | Sortie | 1 000 requêtes | Vérifié le |
|---|---|---:|---:|---:|---|
| [OpenAI](https://developers.openai.com/api/docs/pricing) | GPT-6.2 Sol | 2 $ | 10 $ | **9,0 $** | 2026-12-21 · à revérifier |
| [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) | Claude Sonnet 5.6 | 2 $ | 10 $ | **9,0 $** | 2026-12-22 |
| [Google](https://ai.google.dev/gemini-api/docs/pricing#gemini-4-carbon) | Gemini 4 Carbon | 4 $ | 20 $ | **18,0 $** | 2026-12-21 · à revérifier |
| [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) | Claude Opus 5.6 | 4 $ | 20 $ | **18,0 $** | 2026-12-22 |
| [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) | Claude Fable 5.2 | 8 $ | 40 $ | **36,0 $** | 2026-12-22 |
| [OpenAI](https://developers.openai.com/api/docs/pricing) | GPT-6.3 Astra | 8 $ | 40 $ | **36,0 $** | 2026-12-21 · à revérifier |

Chaque requête comprend 2 000 jetons en entrée et 500 jetons facturés en sortie. Simulation en contexte court, hors cache, outils et suppléments. Comparez ensuite le coût par réponse correcte sur vos propres cas.

**Évolution depuis le [relevé du 2026-12-21](data/releves/2026-12-21.json)**

- Anthropic · Claude Sonnet 5.6 ajouté au comparatif.
- Anthropic · Claude Opus 5.6 ajouté au comparatif.

## Capacités des modèles

Chaque graphique répond à une question distincte. Les barres vont de 0 à 100. Les résultats proviennent des sources citées et n’ont pas été reproduits ici.

### AGI

Vérifié le 2026-12-21 · à revérifier

![AGI · Résolution de tâches interactives](assets/comparaison-agi.svg)

GPT-6.3 Astra dépasse GPT-6.2 Astra de 12,7 points dans ce protocole. Les budgets diffèrent. Ce test ne mesure ni la distance à l’AGI ni l’autonomie en production. [Protocole et résultats](https://arcprize.org/leaderboard)

[Dernières publications sur l’AGI](docs/statistiques.md#veille-agi)

### Finetuning

Vérifié le 2026-12-21 · à revérifier

![Finetuning · Entraînement complet ou LoRA](assets/comparaison-adaptation.svg)

Sur GPT-2 Medium, LoRA entraîne 0,35 million de paramètres contre 354,92 millions pour l’ajustement complet. Le tableau 3 de l’étude LoRA reprend les références complètes de travaux antérieurs. Cette expérience historique ne prédit pas le gain sur un modèle récent. [Protocole et résultats](https://arxiv.org/html/2106.09685v2)

#### RoBERTa et DeBERTa sur GLUE

![Finetuning · Classement sur GLUE](assets/comparaison-glue.svg)

La moyenne sur huit tâches GLUE se lit séparément du BLEU de GPT-2. Pour DeBERTa XXL, LoRA entraîne 4,7 millions de paramètres contre 1,5 milliard en entraînement complet. Un faible écart de score ne suffit pas à établir une supériorité statistique. [Étude LoRA, tableau 2](https://arxiv.org/html/2106.09685v2)

### RAG

Vérifié le 2026-12-21 · à revérifier

![RAG · Retrouver tous les passages nécessaires](assets/comparaison-rag.svg)

La recherche hybride gagne le plus, tandis que PropRAG conserve le meilleur résultat final. Le tableau 22 de cette prépublication mesure la présence des passages nécessaires parmi les cinq retenus. La qualité de la réponse finale reste à tester. [Protocole et résultats](https://arxiv.org/html/2612.30020v1)

### LLM

Vérifié le 2026-12-21 · à revérifier

![LLM · Connaissances et raisonnement](assets/comparaison-llm.svg)

DeepSeek passe de 58,5 à 75,9 entre V2 et V3 sur ce test. Les résultats proviennent du rapport technique de V3 et concernent les versions indiquées. Pour choisir un modèle actuel, reproduire la comparaison sur des exemples métier. [Protocole et résultats](https://arxiv.org/html/2412.19437v1)

## Top 10

Priorité de lecture sur 30 jours · Deux articles maximum par groupe de sources. [Détail des notes](docs/ranking.md) · [Méthode](docs/methodology.md)

| Rang | Article | Source | Niveau de preuve | Date | Note /100 |
|---:|---|---|---|---|---:|
| 1 | [Voyager ouvre un accès sélectif aux modèles internes](<https://openai.com/index/voyager>) | OpenAI | Annonce officielle | 2026-12-21 | **95,4** |
| 2 | [Des garde-fous sur la recherche automatisée en IA](<https://www.anthropic.com/news/expanding-safeguards-ai-research>) | Anthropic | Annonce officielle | 2026-12-18 | **92,0** |
| 3 | [KNIT — récupérer le passage manquant en RAG](<https://arxiv.org/abs/2612.30020>) | arXiv cs.CL | Prépublication | 2026-12-21 | **91,6** |
| 4 | [GPT-Ada et la simulation physique](<https://openai.com/index/gpt-ada-physics>) | OpenAI | Annonce officielle | 2026-12-21 | **91,4** |
| 5 | [Quand un agent obtient les points sans respecter la consigne](<https://metr.org/five-basic-questions-about-reward-hacking.pdf>) | METR | Note de recherche | 2026-12-19 | **90,8** |
| 6 | [Mistral 5 Nano et Flash, deux modèles ouverts](<https://mistral.ai/news/mistral-5/>) | Mistral | Annonce officielle | 2026-12-17 | **90,6** |
| 7 | [AICC Bench — mesurer le délai avant la bonne réponse](<https://arxiv.org/abs/2612.30293>) | arXiv cs.CL | Prépublication | 2026-12-21 | **90,4** |
| 8 | [Claude change de constitution](<https://www.anthropic.com/news/updating-claudes-constitution>) | Anthropic | Annonce officielle | 2026-12-21 | **90,2** |
| 9 | [Puces IA et Chine — une proposition américaine à surveiller](<https://www.reuters.com/business/retail-consumer/how-new-us-bill-aims-limit-chip-access-chinas-ai-giants-2026-12-21/>) | Reuters | Presse | 2026-12-21 | **90,0** |
| 10 | [Gemini Helium vise les traitements à fort volume](<https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/>) | Google | Note de recherche | 2026-12-18 | **89,8** |

[Tendances et couverture](docs/statistiques.md) · [Archives](digests/) · [Méthode de veille](docs/daily.md)

<!-- GENERATED:END -->

<details>
<summary>Sources, méthode et documentation</summary>

[Répertoire des sources](docs/sources.md) · [Journal des recherches](docs/coverage.md) · [Niveaux de preuve](docs/evidence.md) · [Graphe de connaissances](data/graph.json)

[Comprendre les évaluations AGI](docs/agi.md) · [Panorama des modèles](docs/landscape.md) · [Données des comparaisons](data/comparisons.json)

[Feuille de route](ROADMAP.md) · [Utilisation en local](docs/utilisation.md) · [Contribuer](CONTRIBUTING.md)

Les durées de lecture sont estimées à 200 mots par minute.

</details>

Le code est sous licence MIT. Les textes originaux rédigés par des personnes sont sous licence CC BY 4.0 lorsque les droits le permettent. Les publications tierces restent soumises à leurs propres licences.
