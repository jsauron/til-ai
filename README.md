![TIL AI — Jeanne Sauron, veille et carnet de terrain en IA](assets/til-ai-soie.gif)

[Classements IA](#classements-ia) · [À retenir](#bulletins) · [Applied AI Lab](#applied-ai-lab) · [Modèles et coûts](#modèles-et-coûts) · [AGI](#agi) · [Finetuning](#finetuning) · [RAG](#rag) · [LLM](#llm) · [Top 10](#top-10) · [Couverture](#couverture-de-la-veille)

[![Licence du code MIT](https://img.shields.io/badge/code-MIT-555555.svg?labelColor=111111)](LICENSE)
[![Licence des textes CC BY 4.0](https://img.shields.io/badge/textes-CC%20BY%204.0-555555.svg?labelColor=111111)](LICENSE-CONTENT.md)
[![Étoiles sur GitHub](https://img.shields.io/github/stars/jsauron/til-ai?label=%C3%A9toiles&color=555555&labelColor=111111)](https://github.com/jsauron/til-ai/stargazers)

Je suis **Jeanne Sauron**, ingénieure en solutions d’IA. Je compare les modèles et les méthodes pour décider quoi tester, à quel coût et avec quelles limites.

Codex prépare la veille à 6 h UTC à partir de sources publiques. 



<!-- GENERATED:START -->

## Bulletins

**Dernière édition · [2027-01-02](digests/2027/01/2027-01-02.md)**

- Hermes Agent 1.1.3 transcrit les messages vocaux en local par défaut avec TinyASR, qui détecte 75 langues selon l’éditeur.
- Sur 1 006 documents, Abacus AI mesure une baisse de 2,49 % à 0,50 % des résumés signalés par HHEM avec DIAL et Llama 3.3 70B en BF16.
- À New York, les développeurs de modèles de pointe visés par la loi ont 72 h pour signaler un incident critique, et 24 h en cas de danger physique grave imminent.

Éditions précédentes · [2027-01-01](digests/2027/01/2027-01-01.md) · [2026-12-31](digests/2026/12/2026-12-31.md) · [2026-12-30](digests/2026/12/2026-12-30.md) · [2026-12-29](digests/2026/12/2026-12-29.md) · [2026-12-28](digests/2026/12/2026-12-28.md) · [2026-12-27](digests/2026/12/2026-12-27.md)

[Synthèse](docs/brief-2027-01-02.md) · ~1 min &nbsp; / &nbsp; [Bulletin technique](digests/2027/01/2027-01-02.md) · ~11 min &nbsp; / &nbsp; [Analyse approfondie](docs/radar-2026-12.md) · ~14 min

## Classements IA

Chaque ligne compare les candidats d’un même test. Les ex æquo partagent leur rang. Un tiret indique un rang sans candidat. Les liens ouvrent les graphiques et les sources.

| Domaine | 1er | 2e | 3e | Statut · contrôle | Résultats |
|---|---|---|---|---|---|
| [AGI](#agi) | Anthropic · Claude Opus 5.6 **86,6** | OpenAI · GPT-6.3 Astra **83,0** | Anthropic · Claude Fable 5.2 **81,2** | 🟡 Indicatif · 2027-01-02 | En ligne |
| [Finetuning](#finetuning) | GPT-6.3 Astra · Codex **31,4** | Fable 5.2 · Claude Code **28,7** | Opus 5.5 · Claude Code **26,9** | 🟡 Indicatif · 2027-01-02 | 2026-12-18 |
| [RAG](#rag) | PropRAG **48,3** | Recherche dense **44,6** | MonoT5 **35,8** | 🟡 Indicatif · 2027-01-02 | 2026-12-18 |
| [LLM](#llm) | Claude Opus 5.6 Max **65,0** | Claude Fable 5.2 Max **62,0** | GPT-6.3 Astra Max **61,0** | 🟡 Indicatif · 2027-01-02 | En ligne |
| [Agents IA](#agents-ia) | Gemini 4 Neon **71,0** | Claude Opus 5.6 **63,0** | Gemini Helium **52,0** | 🟡 Indicatif · 2027-01-02 | 2026-12-21 |
| [Code](#code) | Grok 5 Max **68,0** | Grok 4.7 Xhigh **25,0** | — | 🟡 Indicatif · 2027-01-02 | 2026-12-31 |
| [Multimodal](#multimodal) | Claude Opus 5.6 **91,4** | Claude Sonnet 5.6 **82,0** | — | 🟡 Indicatif · 2027-01-02 | 2026-12-21 |
| [Embeddings](#embeddings) | Jina v5.1 omni small **67,1** | Jina v5 omni small **67,0** | Jina v5.1 omni nano / Jina v5 omni nano **65,5** | 🟡 Indicatif · 2027-01-02 | 2026-12-19 |
| [Vitesse](#vitesse) | Grok 5 High **5,0 min** | GPT-6.2 Sol Max **9,4 min** | Gemini Helium Xhigh **12,1 min** | 🟡 Indicatif · 2027-01-02 | En ligne |
| [LoRA et entraînement complet](#lora-et-entraînement-complet) | Encodeur tête · complet **84,6** | Verdict motivé · LoRA **82,7** | Verdict motivé · complet / Encodeur tête · LoRA **82,6** | 🟡 Indicatif · 2027-01-02 | 2026-10-24 |
| [Coût de 1 000 requêtes](#modèles-et-coûts) | GPT-6.2 Sol / Claude Sonnet 5.6 **9,0 $** | — | Gemini 4 Carbon / Claude Opus 5.6 **18,0 $** | 🔢 Simulation · 2027-01-02 | Tarifs à jour |

**Lecture du relevé du 2027-01-02**

- 🟢 **Consolidé** (0) · Moyenne d’au moins deux études indépendantes de 90 jours maximum, contrôlées le jour du relevé, avec le même protocole et au moins deux candidats communs.
- 🟡 **Indicatif** (10) · Une étude de 90 jours maximum ou un classement en ligne contrôlé le jour du relevé.
- ⚪ **Historique** (0) · Étude de plus de 90 jours, date de publication inconnue ou dernier contrôle antérieur au relevé.
- 🔢 **Simulation** · Coût calculé à la date du relevé. Le tableau des tarifs précise le dernier contrôle de chaque fournisseur.

« Résultats » indique la publication de l’étude ou un relevé en ligne. Le contrôle date la vérification de la source. [Méthode et périmètres](docs/daily.md#classements-et-protocoles).

## Modèles et coûts

![Coût des modèles par ordre croissant](assets/comparaison-couts.svg)

Le tableau signale les tarifs « à revérifier ». Le classement porte uniquement sur le coût.

Tarifs standard en dollars américains · [Historique](data/releves/) · Relevé du 2027-01-02. Entrée et sortie par million de jetons. Cliquez sur un fournisseur pour vérifier son tarif.

| Fournisseur | Modèle | Entrée | Sortie | 1 000 requêtes | Vérifié le |
|---|---|---:|---:|---:|---|
| [OpenAI](https://developers.openai.com/api/docs/pricing) | GPT-6.2 Sol | 2 $ | 10 $ | **9,0 $** | 2027-01-02 |
| [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) | Claude Sonnet 5.6 | 2 $ | 10 $ | **9,0 $** | 2027-01-02 |
| [Google](https://ai.google.dev/gemini-api/docs/pricing#gemini-4-carbon) | Gemini 4 Carbon | 4 $ | 20 $ | **18,0 $** | 2027-01-02 |
| [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) | Claude Opus 5.6 | 4 $ | 20 $ | **18,0 $** | 2027-01-02 |
| [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) | Claude Fable 5.2 | 8 $ | 40 $ | **36,0 $** | 2027-01-02 |
| [OpenAI](https://developers.openai.com/api/docs/pricing) | GPT-6.3 Astra | 8 $ | 40 $ | **36,0 $** | 2027-01-02 |

Chaque requête comprend 2 000 jetons en entrée et 500 jetons facturés en sortie. Simulation en contexte court, hors cache, outils et suppléments. Comparez ensuite le coût par réponse correcte sur vos propres cas.

Aucun changement relevé parmi les tarifs revérifiés depuis le 2027-01-01.

## Capacités des modèles

### AGI

🟡 **Indicatif** · Dernier contrôle le 2027-01-02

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

🟡 **Indicatif** · Dernier contrôle le 2027-01-02

![Finetuning · Thinking Machines Lab](assets/comparaison-adaptation-etude.svg)

[Thinking Machines Lab](https://thinkingmachines.ai/news/tinkerbench/) · TinkerBench · Pareto lift sur 100 · 250 $ · 3 essais · Publié le 2026-12-18 · Vérifié le 2027-01-02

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

### RAG

🟡 **Indicatif** · Dernier contrôle le 2027-01-02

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

🟡 **Indicatif** · Dernier contrôle le 2027-01-02

![LLM · Artificial Analysis](assets/comparaison-llm-etude.svg)

[Artificial Analysis](https://artificialanalysis.ai/leaderboards/models) · Artificial Analysis Intelligence Index · Points · Relevé en ligne le 2027-01-02 · Vérifié le 2027-01-02

Même sélection pour LLM et Vitesse, les configurations déjà suivies et les nouvelles entrées parmi les premières de l’indice du tableau « Current », revérifiées le jour du relevé. Configuration « Default Fallback » pour Claude. Le score agrège plusieurs tâches.

<details><summary>Scores de l’étude</summary>

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | Claude Opus 5.6 Max | 65,0 |
| 2 | Claude Fable 5.2 Max | 62,0 |
| 3 | GPT-6.3 Astra Max | 61,0 |
| 4 | Grok 5 High | 60,0 |
| 5 | Gemini 4 Neon Xhigh | 59,0 |
| 5 | Claude Sonnet 5.6 Max | 59,0 |
| 7 | Gemini 4 Carbon High | 55,0 |
| 7 | Gemini Helium Xhigh | 55,0 |
| 9 | GPT-6.2 Sol Max | 54,0 |
| 10 | Gemini 4 Hydrogen Xhigh | 51,0 |
| 11 | GPT-6.1 Terra Max | 47,0 |

</details>

<details><summary>Référence antérieure · LLM · Connaissances et raisonnement</summary>

Dernier contrôle le 2027-01-02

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

</details>

### Agents IA

🟡 **Indicatif** · Dernier contrôle le 2027-01-02

![Agents IA · Anthropic](assets/comparaison-agents-etude.svg)

[Anthropic](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) · AutomationBench 1.5 · Tâches métier réussies (%) · Publié le 2026-12-21 · Vérifié le 2027-01-02

Tableau « Latest » de l’éditeur, aux niveaux d’effort publiés. Le test porte sur des processus métier, pas sur la seule assistance client.

<details><summary>Scores de l’étude</summary>

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | Gemini 4 Neon | 71,0 |
| 2 | Claude Opus 5.6 | 63,0 |
| 3 | Gemini Helium | 52,0 |
| 4 | Claude Sonnet 5.6 | 50,0 |
| 5 | GPT-6.3 Astra | 45,0 |

</details>

<details><summary>Autre relevé · Tau2-bench Retail · Assistance client en plusieurs échanges (%)</summary>

[OpenAI](https://openai.com/index/introducing-gpt-5-2/) · Tau2-bench Retail · Assistance client en plusieurs échanges (%) · Publié le 2025-12-11 · Vérifié le 2027-01-02

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | GPT-5.2 Thinking | 82,0 |
| 2 | GPT-5.1 Thinking | 77,9 |

</details>

### Code

🟡 **Indicatif** · Dernier contrôle le 2027-01-02

![Code · Artificial Analysis](assets/comparaison-coding-etude.svg)

[Artificial Analysis](https://artificialanalysis.ai/articles/grok-5) · Terminal-Bench 4.1 · Tâches réussies dans un terminal (%) · Publié le 2026-12-31 · Vérifié le 2027-01-02

<details><summary>Scores de l’étude</summary>

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | Grok 5 Max | 68,0 |
| 2 | Grok 4.7 Xhigh | 25,0 |

</details>

<details><summary>Autre relevé · Terminal-Bench 4.1 · Tâches réussies dans un terminal (%)</summary>

[Anthropic](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) · Terminal-Bench 4.1 · Tâches réussies dans un terminal (%) · Publié le 2026-12-21 · Vérifié le 2027-01-02

Tableau « Latest » de l’éditeur, aux niveaux d’effort publiés. Le résultat dépend aussi des outils et de l’environnement de l’agent.

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | Claude Opus 5.6 | 73,0 |
| 2 | Claude Sonnet 5.6 | 67,9 |
| 3 | GPT-6.3 Astra | 67,3 |
| 4 | Gemini 4 Neon | 65,2 |
| 5 | Gemini Helium | 60,0 |

</details>

<details><summary>Autre relevé · SWE-bench Verified · Problèmes résolus (%)</summary>

[OpenAI](https://openai.com/index/introducing-gpt-5-2/) · SWE-bench Verified · Problèmes résolus (%) · Publié le 2025-12-11 · Vérifié le 2027-01-02

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | GPT-5.2 Thinking | 80,0 |
| 2 | GPT-5.1 Thinking | 76,3 |

</details>

### Multimodal

🟡 **Indicatif** · Dernier contrôle le 2027-01-02

![Multimodal · Anthropic](assets/comparaison-vision-etude.svg)

[Anthropic](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) · BenchCAD 2.1 · Raisonnement visuel avec outils (%) · Publié le 2026-12-21 · Vérifié le 2027-01-02

Tableau « Latest » de l’éditeur, aux niveaux d’effort publiés. Seuls deux scores sont publiés dans cette sélection. Une valeur absente ne vaut jamais zéro.

<details><summary>Scores de l’étude</summary>

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | Claude Opus 5.6 | 91,4 |
| 2 | Claude Sonnet 5.6 | 82,0 |

</details>

<details><summary>Autre relevé · CharXiv · Raisonnement sur figures sans outils (%)</summary>

[OpenAI](https://openai.com/index/introducing-gpt-5-2/) · CharXiv · Raisonnement sur figures sans outils (%) · Publié le 2025-12-11 · Vérifié le 2027-01-02

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | GPT-5.2 Thinking | 82,1 |
| 2 | GPT-5.1 Thinking | 67,0 |

</details>

### Embeddings

🟡 **Indicatif** · Dernier contrôle le 2027-01-02

![Embeddings · Jina AI](assets/comparaison-embeddings-etude.svg)

[Jina AI](https://jina.ai/news/jina-embeddings-v5-1-omni-stronger-image-audio-and-video-embeddings-at-the-same-size/) · MTEB Multilingual v2 · Texte, moyenne sur 131 tâches · Publié le 2026-12-19 · Vérifié le 2027-01-02

Colonne texte du premier tableau de Jina AI. Les résultats audio, image et vidéo restent séparés.

<details><summary>Scores de l’étude</summary>

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | Jina v5.1 omni small | 67,1 |
| 2 | Jina v5 omni small | 67,0 |
| 3 | Jina v5.1 omni nano | 65,5 |
| 3 | Jina v5 omni nano | 65,5 |
| 5 | BidirLM-Omni-2.5B-Embedding | 63,5 |
| 6 | EmbeddingGemma 2 | 60,5 |
| 7 | Ovis-Omni-Embedding-3B | 60,2 |
| 8 | LCO-Embedding-Omni-7B | 59,5 |
| 9 | e5-omni-7B | 58,1 |
| 10 | LCO-Embedding-Omni-3B | 57,4 |

</details>

<details><summary>Autre relevé · MTEB · Score moyen sur les tâches en anglais</summary>

[OpenAI](https://openai.com/index/new-embedding-models-and-api-updates/) · MTEB · Score moyen sur les tâches en anglais · Publié le 2024-01-25 · Vérifié le 2027-01-02

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | text-embedding-3-large | 64,6 |
| 2 | text-embedding-3-small | 62,3 |
| 3 | text-embedding-ada-002 | 61,0 |

</details>

### Vitesse

🟡 **Indicatif** · Dernier contrôle le 2027-01-02

![Vitesse · Artificial Analysis](assets/comparaison-speed-etude.svg)

[Artificial Analysis](https://artificialanalysis.ai/leaderboards/models) · Artificial Analysis · Durée par tâche (min) · Plus court = mieux · Relevé en ligne le 2027-01-02 · Vérifié le 2027-01-02

Même sélection pour LLM et Vitesse, les configurations déjà suivies et les nouvelles entrées parmi les premières de l’indice du tableau « Current », revérifiées le jour du relevé. Configuration « Default Fallback » pour Claude. Le classement porte sur la durée de la tâche entière, pas sur le débit de génération. Une barre plus courte correspond à un temps plus faible.

<details><summary>Scores de l’étude</summary>

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | Grok 5 High | 5,0 min |
| 2 | GPT-6.2 Sol Max | 9,4 min |
| 3 | Gemini Helium Xhigh | 12,1 min |
| 4 | Gemini 4 Hydrogen Xhigh | 14,3 min |
| 5 | GPT-6.1 Terra Max | 15,2 min |
| 6 | GPT-6.3 Astra Max | 18,7 min |
| 7 | Gemini 4 Neon Xhigh | 22,3 min |
| 7 | Claude Sonnet 5.6 Max | 22,3 min |
| 9 | Claude Opus 5.6 Max | 27,9 min |
| 10 | Gemini 4 Carbon High | 28,1 min |
| 11 | Claude Fable 5.2 Max | 51,9 min |

</details>

<details><summary>Autre relevé · API · Vitesse relative annoncée (GPT-4 Turbo = 1×)</summary>

[OpenAI](https://openai.com/index/hello-gpt-4o/) · API · Vitesse relative annoncée (GPT-4 Turbo = 1×) · Publié le 2024-05-13 · Vérifié le 2027-01-02

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | GPT-4o | 2,0× |
| 2 | GPT-4 Turbo | 1,0× |

</details>

### LoRA et entraînement complet

🟡 **Indicatif** · Dernier contrôle le 2027-01-02

![LoRA et entraînement complet · Alderete et al.](assets/comparaison-lora-etude.svg)

[Alderete et al.](https://arxiv.org/pdf/2610.33813) · Aegis 2.0 · Exactitude équilibrée (%) · 29 095 exemples · Publié le 2026-10-24 · Vérifié le 2027-01-02

Prépublication, tableau 2, lignes 1 à 8. Comparer les deux entraînements à format identique. Les moyennes portent sur 9 ou 15 initialisations. Un écart de 0,1 point ne suffit pas à départager les méthodes.

<details><summary>Scores de l’étude</summary>

| Rang | Candidat | Score |
|---:|---|---:|
| 1 | Encodeur tête · complet | 84,6 |
| 2 | Verdict motivé · LoRA | 82,7 |
| 3 | Verdict motivé · complet | 82,6 |
| 3 | Encodeur tête · LoRA | 82,6 |
| 5 | Verdict · complet | 81,3 |
| 6 | Décodeur tête · complet | 80,8 |
| 7 | Verdict · LoRA | 78,7 |
| 8 | Décodeur tête · LoRA | 78,0 |

</details>

<details><summary>Référence antérieure · Finetuning · Entraînement complet ou LoRA</summary>

Dernier contrôle le 2027-01-02

![Finetuning · Entraînement complet ou LoRA](assets/comparaison-adaptation.svg)

[OpenAI GPT-2 · E2E NLG · Score BLEU et millions de paramètres entraînés](https://arxiv.org/html/2106.09685v2) · Version du 2021-10-16

Sur GPT-2 Medium, LoRA entraîne 0,35 million de paramètres contre 354,92 millions pour l’ajustement complet. Le tableau 3 de l’étude LoRA reprend les références complètes de travaux antérieurs. Cette expérience historique ne prédit pas le gain sur un modèle récent.

<details><summary>Résultats de la source</summary>

- GPT-2 Medium · LoRA — 70,4 · 0,35 M
- GPT-2 Large · LoRA — 70,4 · 0,77 M
- GPT-2 Large · complet — 68,5 · 774,03 M
- GPT-2 Medium · complet — 68,2 · 354,92 M

</details>

</details>

## Applied AI Lab

Peut-on retrouver les sources qui répondent à une question sur l’actualité IA ? Les deux expériences utilisent **15 notices des bulletins de veille**, 24 questions annotées et 33 extraits justificatifs. Le corpus est figé au 2026-12-23 pour pouvoir reproduire les comparaisons.

[Consulter les sources](experiments/corpus.json) · [Questions et extraits](experiments/questions.json) · [Reproduire les mesures](experiments/README.md)

### [LAB-01 · La recherche hybride améliore-t-elle le classement ?](experiments/001-hybrid-retrieval/)

![Rappel à 3 de BM25 et de la fusion réordonnée · 95,83 % et 95,83 %](assets/lab-01.svg)

Parmi les 3 premiers résultats, BM25 atteint **95,83 %** de rappel contre **97,92 %** pour la fusion seule et **95,83 %** après réordonnancement. Le MRR favorise un premier résultat pertinent haut placé. Le nDCG tient compte du rang de tous les documents pertinents.

### [LAB-02 · Que gagne-t-on à faire chevaucher les passages ?](experiments/002-chunking-strategies/)

![Couverture des extraits avec et sans chevauchement · 60,42 % et 47,92 %](assets/lab-02.svg)

Le chevauchement fait passer la couverture de **47,92 % à 60,42 %** avec **29,4 %** de termes supplémentaires à indexer. Ce volume inclut les répétitions. Les extraits sont comparés aux textes archivés.

## Top 10

Priorité de lecture sur 30 jours · Deux articles maximum par groupe de sources. [Détail des notes](docs/ranking.md) · [Méthode](docs/methodology.md)

| Rang | Article | Source | Niveau de preuve | Date | Note /100 |
|---:|---|---|---|---|---:|
| 1 | [Hermes Agent transcrit la voix en local par défaut](<https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.3>) | Nous Research | Annonce officielle | 2027-01-01 | **94,6** |
| 2 | [Les tests de l’Assistant n8n peuvent appeler les vrais outils](<https://github.com/n8n-io/n8n/releases/tag/n8n%403.8.4>) | n8n | Annonce officielle | 2026-12-30 | **94,2** |
| 3 | [Quand faut-il demander à un agent de vérifier son travail ?](<https://arxiv.org/abs/2612.48948>) | Yiming Liu et al. · arXiv | Prépublication | 2026-12-30 | **91,6** |
| 4 | [TRL 1.21.0 réduit le coût de l’attention sur les trajectoires ramifiées](<https://github.com/huggingface/trl/releases/tag/v1.21.0>) | Hugging Face | Annonce officielle | 2026-12-29 | **91,2** |
| 5 | [LangGraph peut purger les historiques PostgreSQL avec DeltaChannel](<https://github.com/langchain-ai/langgraph/releases/tag/checkpointpostgres%3D%3D3.3.1>) | LangGraph | Annonce officielle | 2026-12-29 | **91,2** |
| 6 | [Un agent peut réussir ses étapes et échouer sur la mission](<https://arxiv.org/abs/2612.51073>) | Zheng Jiang et al. | Prépublication | 2026-12-31 | **91,0** |
| 7 | [n8n évite de couper les comptes rendus légèrement trop longs](<https://github.com/n8n-io/n8n/releases/tag/n8n%403.8.6>) | n8n | Annonce officielle | 2027-01-01 | **89,0** |
| 8 | [Langfuse détaille le coût de chaque tour de conversation](<https://github.com/langfuse/langfuse/releases/tag/v4.108.0>) | Langfuse | Annonce officielle | 2026-12-31 | **88,8** |
| 9 | [Pydantic AI charge les compétences MCP à la demande](<https://github.com/pydantic/pydantic-ai/releases/tag/v2.85.0>) | Pydantic AI | Annonce officielle | 2026-12-28 | **88,6** |
| 10 | [Qwen Code sépare la planification de l’exécution](<https://github.com/QwenLM/qwen-code/releases/tag/v0.34.0>) | Qwen Code | Annonce officielle | 2026-12-29 | **88,4** |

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
