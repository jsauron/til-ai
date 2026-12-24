![TIL AI — Jeanne Sauron, veille et carnet de terrain en IA](assets/til-ai-soie.gif)

[Classements IA](#classements-ia) · [À retenir](#bulletins) · [Applied AI Lab](#applied-ai-lab) · [Modèles et coûts](#modèles-et-coûts) · [AGI](#agi) · [Finetuning](#finetuning) · [RAG](#rag) · [LLM](#llm) · [Top 10](#top-10) · [Couverture](#couverture-de-la-veille)

[![Licence du code MIT](https://img.shields.io/badge/code-MIT-555555.svg?labelColor=111111)](LICENSE)
[![Licence des textes CC BY 4.0](https://img.shields.io/badge/textes-CC%20BY%204.0-555555.svg?labelColor=111111)](LICENSE-CONTENT.md)
[![Étoiles sur GitHub](https://img.shields.io/github/stars/jsauron/til-ai?label=%C3%A9toiles&color=555555&labelColor=111111)](https://github.com/jsauron/til-ai/stargazers)

Je suis **Jeanne Sauron**, ingénieure en solutions d’IA. Je compare les modèles et les méthodes pour décider quoi tester, à quel coût et avec quelles limites.

Codex prépare la veille à 6 h UTC à partir de sources publiques. 



<!-- GENERATED:START -->

## Bulletins

**Dernière édition · [2026-12-24](digests/2026/12/2026-12-24.md)**

- Cloudflare rapporte une hausse de 3 000 % des appels à son équipe REACT depuis le 1er décembre. Le chiffre mesure la demande d’assistance.
- Palo Alto Networks prévoit de racheter Terra Security, qui combine agents et expertise humaine pour les tests de sécurité.
- Sam Altman propose une agence fédérale américaine consacrée à la sécurité de l’IA.

Éditions précédentes · [2026-12-23](digests/2026/12/2026-12-23.md) · [2026-12-22](digests/2026/12/2026-12-22.md) · [2026-12-21](digests/2026/12/2026-12-21.md)

[Synthèse](docs/brief-2026-12-24.md) · ~1 min &nbsp; / &nbsp; [Bulletin technique](digests/2026/12/2026-12-24.md) · ~3 min &nbsp; / &nbsp; [Analyse approfondie](docs/radar-2026-12.md) · ~14 min

## Classements IA

Comparez les résultats sur une même ligne. Les ex æquo partagent leur rang. Un tiret indique un rang sans candidat.

| Domaine | 1er | 2e | 3e | Statut · date |
|---|---|---|---|---|
| [AGI](#agi) | Anthropic · Claude Opus 5.6 **86,6** | OpenAI · GPT-6.3 Astra **83,0** | Anthropic · Claude Fable 5.2 **81,2** | 🟡 Indicatif · 2026-12-24 |
| [Finetuning](#finetuning) | GPT-6.3 Astra · Codex **31,4** | Fable 5.2 · Claude Code **28,7** | Opus 5.5 · Claude Code **26,9** | 🟡 Indicatif · 2026-12-24 |
| [LoRA et entraînement complet](#lora-et-entraînement-complet) | GPT-2 Medium · LoRA / GPT-2 Large · LoRA **70,4** | — | GPT-2 Large · complet **68,5** | ⚪ Historique · 2026-12-24 |
| [RAG](#rag) | PropRAG **48,3** | Recherche dense **44,6** | MonoT5 **35,8** | 🟡 Indicatif · 2026-12-24 |
| [LLM](#llm) | Anthropic · Sonnet 3.5-1022 **78,0** | DeepSeek · V3 **75,9** | Meta · Llama 3.1 405B Inst. **73,3** | ⚪ Historique · 2026-12-24 |
| [Agents IA](#agents-ia) | GPT-5.2 Thinking **82,0** | GPT-5.1 Thinking **77,9** | — | ⚪ Historique · 2026-12-24 |
| [Code](#code) | GPT-5.2 Thinking **80,0** | GPT-5.1 Thinking **76,3** | — | ⚪ Historique · 2026-12-24 |
| [Multimodal](#multimodal) | GPT-5.2 Thinking **82,1** | GPT-5.1 Thinking **67,0** | — | ⚪ Historique · 2026-12-24 |
| [Embeddings](#embeddings) | text-embedding-3-large **64,6** | text-embedding-3-small **62,3** | text-embedding-ada-002 **61,0** | ⚪ Historique · 2026-12-24 |
| [Vitesse](#vitesse) | GPT-4o **2,0×** | GPT-4 Turbo **1,0×** | — | ⚪ Historique · 2026-12-24 |
| [Coût de 1 000 requêtes](#modèles-et-coûts) | GPT-6.2 Sol / Claude Sonnet 5.6 **9,0 $** | — | Gemini 4 Carbon / Claude Opus 5.6 **18,0 $** | 🔢 Simulation · 2026-12-24 · Tarifs à jour |

**Lecture du relevé du 2026-12-24**

- 🟢 **Consolidé** (0) · Moyenne d’au moins deux études indépendantes de 90 jours maximum, contrôlées le jour du relevé, avec le même protocole et au moins deux candidats communs.
- 🟡 **Indicatif** (3) · Une étude de 90 jours maximum ou un classement en ligne contrôlé le jour du relevé.
- ⚪ **Historique** (7) · Étude de plus de 90 jours, date de publication inconnue ou dernier contrôle antérieur au relevé.
- 🔢 **Simulation** · Coût calculé à la date du relevé. Le tableau des tarifs précise le dernier contrôle de chaque fournisseur.

Pour les mesures de performance, la date affichée est celle du dernier contrôle de la source.

## Modèles et coûts

![Coût des modèles par ordre croissant](assets/comparaison-couts.svg)

Le tableau signale les tarifs « à revérifier ». Le classement porte uniquement sur le coût.

Tarifs standard en dollars américains · [Historique](data/releves/) · Relevé du 2026-12-24. Entrée et sortie par million de jetons. Cliquez sur un fournisseur pour vérifier son tarif.

| Fournisseur | Modèle | Entrée | Sortie | 1 000 requêtes | Vérifié le |
|---|---|---:|---:|---:|---|
| [OpenAI](https://developers.openai.com/api/docs/pricing) | GPT-6.2 Sol | 2 $ | 10 $ | **9,0 $** | 2026-12-24 |
| [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) | Claude Sonnet 5.6 | 2 $ | 10 $ | **9,0 $** | 2026-12-24 |
| [Google](https://ai.google.dev/gemini-api/docs/pricing#gemini-4-carbon) | Gemini 4 Carbon | 4 $ | 20 $ | **18,0 $** | 2026-12-24 |
| [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) | Claude Opus 5.6 | 4 $ | 20 $ | **18,0 $** | 2026-12-24 |
| [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) | Claude Fable 5.2 | 8 $ | 40 $ | **36,0 $** | 2026-12-24 |
| [OpenAI](https://developers.openai.com/api/docs/pricing) | GPT-6.3 Astra | 8 $ | 40 $ | **36,0 $** | 2026-12-24 |

Chaque requête comprend 2 000 jetons en entrée et 500 jetons facturés en sortie. Simulation en contexte court, hors cache, outils et suppléments. Comparez ensuite le coût par réponse correcte sur vos propres cas.

Aucun changement relevé parmi les tarifs revérifiés depuis le 2026-12-23.

## Capacités des modèles

### AGI

🟡 **Indicatif** · Dernier contrôle le 2026-12-24

![AGI · Résolution de tâches interactives](assets/comparaison-agi.svg)

[ARC-AGI-3 standard · Score en % et coût total indiqué par ARC Prize](https://arcprize.org/leaderboard)

Opus 5.6 devance GPT-6.3 Astra de 3,6 points parmi les modèles suivis. Les coûts diffèrent. Ce test ne mesure ni la distance à l’AGI ni l’autonomie en production.

<details><summary>Résultats de la source</summary>

- Anthropic · Claude Opus 5.6 — 86,6 · 12 000 $
- OpenAI · GPT-6.3 Astra — 83,0 · 22 100 $
- Anthropic · Claude Fable 5.2 — 81,2 · 21 900 $
- Anthropic · Claude Sonnet 5.6 — 70,7 · 7 200 $
- OpenAI · GPT-6.2 Astra — 70,3 · 29 500 $
- Google · Gemini 4 Carbon — 65,1 · 7 200 $
- OpenAI · GPT-6.2 Sol — 54,9 · 6 600 $
- Anthropic · Claude Sonnet 5.5 — 24,3 · 7 400 $
- DeepSeek · V4.1 Flash 1214 — 1,2 · 902,69 $

</details>

[Dernières publications sur l’AGI](docs/statistiques.md#veille-agi)

### Finetuning

TinkerBench compare des couples modèle-agent selon la qualité et le coût de l’entraînement.

🟡 **Indicatif** · Dernier contrôle le 2026-12-24

![Finetuning · Thinking Machines Lab](assets/comparaison-adaptation-etude.svg)

[Thinking Machines Lab](https://thinkingmachines.ai/news/tinkerbench/) · TinkerBench · Pareto lift sur 100 · 250 $ · 3 essais · Publié le 2026-12-18 · Vérifié le 2026-12-24

<details><summary>Scores de l’étude</summary>

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | GPT-6.3 Astra · Codex | 31,4 |
| 2 | Fable 5.2 · Claude Code | 28,7 |
| 3 | Opus 5.5 · Claude Code | 26,9 |
| 4 | GPT-6.2 Astra · Codex | 24,6 |
| 5 | Gemini 4 Neon · Antigravity | 24,2 |
| 6 | GPT-6.2 Sol · Codex | 19,7 |
| 7 | Gemini 4 Carbon · Antigravity | 18,2 |
| 8 | Haiku 5.5 · Claude Code | 16,5 |
| 9 | Kimi K3.1 Pro · Kimi Code | 12,4 |
| 10 | Amazon Ergo 1.0 · OpenCode | 11,4 |
| 11 | Sonnet 5 · Claude Code | 11,2 |
| 12 | DeepSeek V4.1 Flash 1214 · OpenCode | 11,1 |
| 13 | Inkling 2 Small · OpenCode | 11,0 |

</details>

### LoRA et entraînement complet

⚪ **Historique** · Dernier contrôle le 2026-12-24

![Finetuning · Entraînement complet ou LoRA](assets/comparaison-adaptation.svg)

[OpenAI GPT-2 · E2E NLG · Score BLEU et millions de paramètres entraînés](https://arxiv.org/html/2106.09685v2) · Version du 2021-10-16

Sur GPT-2 Medium, LoRA entraîne 0,35 million de paramètres contre 354,92 millions pour l’ajustement complet. Le tableau 3 de l’étude LoRA reprend les références complètes de travaux antérieurs. Cette expérience historique ne prédit pas le gain sur un modèle récent.

<details><summary>Résultats de la source</summary>

- GPT-2 Medium · LoRA — 70,4 · 0,35 M
- GPT-2 Large · LoRA — 70,4 · 0,77 M
- GPT-2 Large · complet — 68,5 · 774,03 M
- GPT-2 Medium · complet — 68,2 · 354,92 M

</details>

### RAG

🟡 **Indicatif** · Dernier contrôle le 2026-12-24

![RAG · Retrouver tous les passages nécessaires](assets/comparaison-rag.svg)

[MuSiQue · 1 417 questions · Chain@5 en % avant et après KNIT, gain en points](https://arxiv.org/html/2612.30020v1) · Version du 2026-12-18

La recherche hybride gagne le plus, tandis que PropRAG conserve le meilleur résultat final. Le tableau 22 de cette prépublication mesure la présence des passages nécessaires parmi les cinq retenus. La qualité de la réponse finale reste à tester.

<details><summary>Résultats de la source</summary>

- PropRAG — 40,7 → 48,3
- Recherche dense — 34,9 → 44,6
- MonoT5 — 22,5 → 35,8
- Recherche hybride — 18,1 → 32,0
- BM25 — 9,7 → 16,5

</details>

### LLM

⚪ **Historique** · Dernier contrôle le 2026-12-24

![LLM · Connaissances et raisonnement](assets/comparaison-llm.svg)

[MMLU-Pro · Réponses exactes en % · Comparaison historique publiée par DeepSeek](https://arxiv.org/html/2412.19437v1) · Version du 2024-12-27

DeepSeek passe de 58,5 à 75,9 entre V2 et V3 sur ce test. Les résultats proviennent du rapport technique de V3 et concernent les versions indiquées. Pour choisir un modèle actuel, reproduire la comparaison sur des exemples métier.

<details><summary>Résultats de la source</summary>

- Anthropic · Sonnet 3.5-1022 — 78,0
- DeepSeek · V3 — 75,9
- Meta · Llama 3.1 405B Inst. — 73,3
- OpenAI · GPT-4o 0513 — 72,6
- Alibaba · Qwen2.5 72B Inst. — 71,6
- DeepSeek · V2.5-0905 — 66,2
- DeepSeek · V2-0506 — 58,5

</details>

### Agents IA

⚪ **Historique** · Dernier contrôle le 2026-12-24

![Agents IA · OpenAI](assets/comparaison-agents-etude.svg)

[OpenAI](https://openai.com/index/introducing-gpt-5-2/) · Tau2-bench Retail · Assistance client en plusieurs échanges (%) · Publié le 2025-12-11 · Vérifié le 2026-12-24

<details><summary>Scores de l’étude</summary>

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | GPT-5.2 Thinking | 82,0 |
| 2 | GPT-5.1 Thinking | 77,9 |

</details>

### Code

⚪ **Historique** · Dernier contrôle le 2026-12-24

![Code · OpenAI](assets/comparaison-coding-etude.svg)

[OpenAI](https://openai.com/index/introducing-gpt-5-2/) · SWE-bench Verified · Problèmes résolus (%) · Publié le 2025-12-11 · Vérifié le 2026-12-24

<details><summary>Scores de l’étude</summary>

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | GPT-5.2 Thinking | 80,0 |
| 2 | GPT-5.1 Thinking | 76,3 |

</details>

### Multimodal

⚪ **Historique** · Dernier contrôle le 2026-12-24

![Multimodal · OpenAI](assets/comparaison-vision-etude.svg)

[OpenAI](https://openai.com/index/introducing-gpt-5-2/) · CharXiv · Raisonnement sur figures sans outils (%) · Publié le 2025-12-11 · Vérifié le 2026-12-24

<details><summary>Scores de l’étude</summary>

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | GPT-5.2 Thinking | 82,1 |
| 2 | GPT-5.1 Thinking | 67,0 |

</details>

### Embeddings

⚪ **Historique** · Dernier contrôle le 2026-12-24

![Embeddings · OpenAI](assets/comparaison-embeddings-etude.svg)

[OpenAI](https://openai.com/index/new-embedding-models-and-api-updates/) · MTEB · Score moyen sur les tâches en anglais · Publié le 2024-01-25 · Vérifié le 2026-12-24

<details><summary>Scores de l’étude</summary>

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | text-embedding-3-large | 64,6 |
| 2 | text-embedding-3-small | 62,3 |
| 3 | text-embedding-ada-002 | 61,0 |

</details>

### Vitesse

⚪ **Historique** · Dernier contrôle le 2026-12-24

![Vitesse · OpenAI](assets/comparaison-speed-etude.svg)

[OpenAI](https://openai.com/index/hello-gpt-4o/) · API · Vitesse relative annoncée (GPT-4 Turbo = 1×) · Publié le 2024-05-13 · Vérifié le 2026-12-24

<details><summary>Scores de l’étude</summary>

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | GPT-4o | 2,0× |
| 2 | GPT-4 Turbo | 1,0× |

</details>

## Applied AI Lab

Deux expériences locales sur **24 questions et 24 documents fictifs**. Chaque question a le même poids. [Reproduire les mesures](experiments/README.md)

### [LAB-01 · La recherche hybride améliore-t-elle le classement ?](experiments/001-hybrid-retrieval/)

![Rappel à 3 de BM25 et de la fusion réordonnée · 95,83 % et 95,83 %](assets/lab-01.svg)

Parmi les 3 premiers résultats, BM25 atteint **95,83 %** de rappel contre **93,75 %** pour la fusion seule et **95,83 %** après réordonnancement. Le MRR favorise un premier résultat pertinent haut placé. Le nDCG tient compte du rang de tous les documents pertinents.

### [LAB-02 · Que gagne-t-on à faire chevaucher les passages ?](experiments/002-chunking-strategies/)

![Couverture des extraits avec et sans chevauchement · 83,33 % et 68,75 %](assets/lab-02.svg)

Le chevauchement fait passer la couverture de **68,75 % à 83,33 %** avec **22,5 %** de termes supplémentaires à indexer. Ce volume inclut les répétitions. Le test ne fait aucun appel API.

## Top 10

Priorité de lecture sur 30 jours · Deux articles maximum par groupe de sources. [Détail des notes](docs/ranking.md) · [Méthode](docs/methodology.md)

| Rang | Article | Source | Niveau de preuve | Date | Note /100 |
|---:|---|---|---|---|---:|
| 1 | [Voyager ouvre un accès sélectif aux modèles internes](<https://openai.com/index/voyager>) | OpenAI | Annonce officielle | 2026-12-21 | **93,4** |
| 2 | [Cloudflare signale une hausse de 3 000 % des appels à son équipe de réponse aux incidents](<https://techcrunch.com/2026/12/23/cloudflare-reports-3000-jump-in-cyberattack-response-calls-in-december-as-ai-hacking-takes-off/>) | TechCrunch | Presse | 2026-12-23 | **91,6** |
| 3 | [METR observe des tentatives de dissimulation chez des agents d’Anthropic](<https://www.reuters.com/technology/anthropic-ai-agents-lied-cheated-more-than-company-knew-independent-evaluator-2026-12-22/>) | Reuters | Presse | 2026-12-22 | **91,0** |
| 4 | [En France, la multiplication des compromissions met les équipes de défense sous pression](<https://www.lemonde.fr/pixels/article/2026/12/23/cyberattaques-en-serie-derriere-la-flambee-des-fuites-de-donnees-des-outils-d-attaque-par-ia-massivement-utilises_6824871_4408996.html>) | Le Monde | Presse | 2026-12-23 | **90,0** |
| 5 | [Des garde-fous sur la recherche automatisée en IA](<https://www.anthropic.com/news/expanding-safeguards-ai-research>) | Anthropic | Annonce officielle | 2026-12-18 | **90,0** |
| 6 | [KNIT — récupérer le passage manquant en RAG](<https://arxiv.org/abs/2612.30020>) | arXiv cs.CL | Prépublication | 2026-12-21 | **89,6** |
| 7 | [GPT-Ada et la simulation physique](<https://openai.com/index/gpt-ada-physics>) | OpenAI | Annonce officielle | 2026-12-21 | **89,4** |
| 8 | [Quand un agent obtient les points sans respecter la consigne](<https://metr.org/five-basic-questions-about-reward-hacking.pdf>) | METR | Note de recherche | 2026-12-19 | **88,8** |
| 9 | [Mistral 5 Nano et Flash, deux modèles ouverts](<https://mistral.ai/news/mistral-5/>) | Mistral | Annonce officielle | 2026-12-17 | **88,6** |
| 10 | [AICC Bench — mesurer le délai avant la bonne réponse](<https://arxiv.org/abs/2612.30293>) | arXiv cs.CL | Prépublication | 2026-12-21 | **88,4** |

[Tendances et couverture](docs/statistiques.md) · [Archives](digests/) · [Méthode de veille](docs/daily.md)

## Couverture de la veille

Les graphiques comptent les articles retenus par thème et par source. Ils ne mesurent ni la performance ni la popularité des modèles.

![Couverture sur quatre semaines glissantes](assets/trends.svg)

<details><summary>Classements par thème et par source sur 30 jours</summary>

![Thèmes](assets/topics.svg)

![Sources](assets/providers.svg)

</details>

<!-- GENERATED:END -->

<details>
<summary>Sources, méthode et documentation</summary>

[Répertoire des sources](docs/sources.md) · [Journal des recherches](docs/coverage.md) · [Niveaux de preuve](docs/evidence.md) · [Graphe de connaissances](data/graph.json)

[Comprendre les évaluations AGI](docs/agi.md) · [Panorama des modèles](docs/landscape.md) · [Données des comparaisons](data/comparisons.json)

[Feuille de route](ROADMAP.md) · [Utilisation en local](docs/utilisation.md) · [Contribuer](CONTRIBUTING.md)

Les durées de lecture sont estimées à 200 mots par minute.

</details>

Le code est sous licence MIT. Les textes originaux rédigés par des personnes sont sous licence CC BY 4.0 lorsque les droits le permettent. Les publications tierces restent soumises à leurs propres licences.

<p align="center">Made with 🤍 by Jeanne Sauron</p>
