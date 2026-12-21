# TIL AI

**AI Engineering Intelligence Hub** — *Track the evolution of AI. Experiment with it. Share what you learn.*

[![License: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-blue.svg)](LICENSE-CONTENT.md)
[![Stars](https://img.shields.io/github/stars/jsauron/til-ai)](https://github.com/jsauron/til-ai/stargazers)

I'm Jeanne Sauron, an AI Solutions Engineer interested in LLMs, RAG, fine-tuning, evaluation and coding agents. This open knowledge base connects technical intelligence with reproducible learning.

- **AI Radar:** automatically collected and AI-assisted summaries; not manually reviewed by default.
- **TIL:** my personal learning notes, authored or genuinely reviewed by me.
- **AI Lab:** hands-on, reproducible experiments with documented limitations.

[December research & provider timeline](docs/radar-2026-12.md) · [Daily research protocol](docs/daily.md)

<!-- GENERATED:START -->

## Global AI Top 10

Rolling 30-day selection from selected publications; score is editorial, not objective.

| Date | Article | Source | Editorial score |
|---|---|---|---:|
| 2026-12-21 | [Voyager ouvre un accès sélectif aux modèles internes](<https://openai.com/index/voyager>) | OpenAI | 96 |
| 2026-12-21 | [Puces IA et Chine — une proposition américaine à surveiller](<https://www.reuters.com/business/retail-consumer/how-new-us-bill-aims-limit-chip-access-chinas-ai-giants-2026-12-21/>) | Reuters | 90 |
| 2026-12-21 | [KNIT — récupérer le passage manquant en RAG](<https://arxiv.org/abs/2612.30020>) | arXiv cs.CL | 89 |
| 2026-12-18 | [Des garde-fous sur la recherche automatisée en IA](<https://www.anthropic.com/news/expanding-safeguards-ai-research>) | Anthropic | 95 |
| 2026-12-18 | [Superviser les décisions expérimentales de Codex](<https://openai.com/index/human-oversight-of-ai-research>) | OpenAI | 94 |
| 2026-12-21 | [AICC Bench — mesurer le délai avant la bonne réponse](<https://arxiv.org/abs/2612.30293>) | arXiv cs.CL | 86 |
| 2026-12-21 | [GPT-Ada et la simulation physique](<https://openai.com/index/gpt-ada-physics>) | OpenAI | 86 |
| 2026-12-18 | [GPT-Live-1.2 ajoute la vidéo en duplex intégral](<https://openai.com/index/introducing-gpt-live-1-2>) | OpenAI | 91 |
| 2026-12-21 | [Agents — localiser la faute quand elle change de position](<https://arxiv.org/abs/2612.30344>) | arXiv cs.CL | 82 |
| 2026-12-16 | [Gemini Live 1 et Live Duplex 1](<https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/>) | Google | 92 |

## AI landscape activity (30 days)

![Story coverage by source](assets/providers.svg)
![Topics covered](assets/topics.svg)

Counts represent sampled published stories, not provider performance.

## Latest seven digests

- [2026-12-21](digests/2026/12/2026-12-21.md)

## Today I Learned

No personal notes yet.

![Personal TILs by topic](assets/learning.svg)

<!-- GENERATED:END -->

## Frontier AI & AGI research map

```mermaid
flowchart LR
  A[Frontier AI] --> B[Models and reasoning]
  A --> C[Agent autonomy and tools]
  A --> D[Multimodal systems]
  A --> E[Efficiency and infrastructure]
  A --> F[Evaluation and safety]
  B --> G[OpenAI / Anthropic / DeepMind / open-weight labs]
  C --> H[MCP / orchestration / coding agents]
  E --> I[Inference / hardware / caching]
  F --> J[Benchmarks / security / reliability]
```

[Provider landscape and model registry](docs/landscape.md) · [Methodology](docs/methodology.md) · [Experiments](experiments/README.md)

## Run locally

```bash
uv sync
uv run python -m scripts.main --dry-run
uv run pytest
uv run ruff check .
```

Python 3.12+ with pip is supported: `python -m pip install -r requirements.txt pytest ruff`.

Codex prepares the daily French edition locally using integrated web search. No separate API credentials are required. See [the publishing guide](docs/methodology.md). Automated commits are attributed to the bot.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). Suggest sources, report errors, share a learning note, or propose a benchmark.

Code: MIT. Original human-authored text: CC BY 4.0 where rights permit. Third-party publications retain their own rights.
