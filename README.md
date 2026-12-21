# TIL AI

**AI engineering radar & field notes**
[Briefings](#briefings) · [Top 10](#top-10) · [Coverage](#coverage) · [Frontier AI](#frontier-ai) · [TIL](#today-i-learned) · [Lab](#engineering-lab)

[![License: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-blue.svg)](LICENSE-CONTENT.md)
[![Stars](https://img.shields.io/github/stars/jsauron/til-ai)](https://github.com/jsauron/til-ai/stargazers)

I'm Jeanne Sauron, an AI Solutions Engineer. I track changes in language models, retrieval, fine-tuning and coding agents to decide which claims are worth testing.

Codex generates the French briefings from public sources. I write the **Today I Learned** notes myself. Briefings currently run on demand and may contain errors.

<!-- GENERATED:START -->

## Briefings

**Latest edition · [2026-12-21](digests/2026/12/2026-12-21.md)**

- [Voyager ouvre un accès sélectif aux modèles internes](https://openai.com/index/voyager)
- [Puces IA et Chine — une proposition américaine à surveiller](https://www.reuters.com/business/retail-consumer/how-new-us-bill-aims-limit-chip-access-chinas-ai-giants-2026-12-21/)
- [GPT-Ada et la simulation physique](https://openai.com/index/gpt-ada-physics)

[Archive](digests/) · [Research protocol](docs/daily.md)

## Top 10

Selected for engineering impact and recency. [Ranking method](docs/methodology.md)

| Rank | Article | Source | Date |
|---:|---|---|---|
| 1 | [Voyager ouvre un accès sélectif aux modèles internes](<https://openai.com/index/voyager>) | OpenAI | 2026-12-21 |
| 2 | [Claude change de constitution](<https://www.anthropic.com/news/updating-claudes-constitution>) | Anthropic | 2026-12-21 |
| 3 | [Puces IA et Chine — une proposition américaine à surveiller](<https://www.reuters.com/business/retail-consumer/how-new-us-bill-aims-limit-chip-access-chinas-ai-giants-2026-12-21/>) | Reuters | 2026-12-21 |
| 4 | [KNIT — récupérer le passage manquant en RAG](<https://arxiv.org/abs/2612.30020>) | arXiv cs.CL | 2026-12-21 |
| 5 | [Des garde-fous sur la recherche automatisée en IA](<https://www.anthropic.com/news/expanding-safeguards-ai-research>) | Anthropic | 2026-12-18 |
| 6 | [Superviser les décisions expérimentales de Codex](<https://openai.com/index/human-oversight-of-ai-research>) | OpenAI | 2026-12-18 |
| 7 | [AICC Bench — mesurer le délai avant la bonne réponse](<https://arxiv.org/abs/2612.30293>) | arXiv cs.CL | 2026-12-21 |
| 8 | [Gemini Helium vise les traitements à fort volume](<https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/>) | Google | 2026-12-18 |
| 9 | [Mistral 5 Nano et Flash, deux modèles ouverts](<https://mistral.ai/news/mistral-5/>) | Mistral | 2026-12-17 |
| 10 | [GPT-Ada et la simulation physique](<https://openai.com/index/gpt-ada-physics>) | OpenAI | 2026-12-21 |

## Coverage

**32 stories** · **11 sources** · **13 topics** from 2026-11-22 to 2026-12-21

This sample reflects editorial coverage. A story may have several topics.

![Stories by source](assets/providers.svg)

![Stories by topic](assets/topics.svg)

## Today I Learned

[Write a note](til/_TEMPLATE.md) · No personal notes published yet.

<!-- GENERATED:END -->

## Frontier AI

| Research question | Evidence to look for |
|---|---|
| Can an agent finish longer tasks independently? | Completion rate at a fixed budget and number of human interventions |
| Can it transfer a skill? | Performance on unfamiliar tasks with held-out examples |
| Can people supervise its decisions? | Missed errors and time spent reviewing tool calls |
| Can a scientific result be reproduced? | Independent replication with accessible data and code |

[Provider map and model registry](docs/landscape.md) · [December 2026 timeline](docs/radar-2026-12.md)

## Engineering lab

[Experiment template](experiments/_TEMPLATE.md) · [Lab index](experiments/README.md)

### Questions from the first edition

- **RAG** — At a fixed context budget, does [KNIT](https://arxiv.org/abs/2612.30020) retrieve every passage needed for a multi-hop answer?
- **Voice** — With [AICC Bench](https://arxiv.org/abs/2612.30293) as a starting point, compare time to first audio with time to a correct answer.
- **Agents** — [Move a fault between two traces](https://arxiv.org/abs/2612.30344) and check whether the diagnosis follows it.

<details>
<summary>Roadmap and local setup</summary>

### Roadmap

- [x] Linked daily brief, rolling Top 10, topic and source charts
- [ ] Verify scheduled local Codex research and GitHub delivery
- [ ] Populate the model registry with dated evidence and track release changes
- [ ] Compare 7, 30 and 90 days of coverage as the archive grows
- [ ] Publish reproducible experiments and link them to personal notes

### Rebuild the dashboard

From the repository root with Python 3.12, run

```bash
python3.12 -m scripts.main --index-only
python3.12 -m unittest discover -s tests
```

These commands rebuild the README and charts from saved records and run offline tests. Codex handles [web research and writing](docs/daily.md) separately. No API key is required.

</details>

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). Suggest sources, report errors, share a learning note, or propose a benchmark.

Code: MIT. Original human-authored text: CC BY 4.0 where rights permit. Third-party publications retain their own rights.
