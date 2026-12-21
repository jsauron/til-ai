# TIL AI

**AI Engineering Intelligence Hub** — *Track the evolution of AI. Experiment with it. Share what you learn.*

[![Daily digest](https://github.com/jsauron/til-ai/actions/workflows/daily-digest.yml/badge.svg)](https://github.com/jsauron/til-ai/actions/workflows/daily-digest.yml)
[![CI](https://github.com/jsauron/til-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/jsauron/til-ai/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-blue.svg)](LICENSE-CONTENT.md)
[![Stars](https://img.shields.io/github/stars/jsauron/til-ai)](https://github.com/jsauron/til-ai/stargazers)

I'm Jeanne Sauron, an AI Solutions Engineer interested in LLMs, RAG, fine-tuning, evaluation and coding agents. This open knowledge base connects technical intelligence with reproducible learning.

- **AI Radar:** automatically collected and AI-assisted summaries; not manually reviewed by default.
- **TIL:** my personal learning notes, authored or genuinely reviewed by me.
- **AI Lab:** hands-on, reproducible experiments with documented limitations.

<!-- GENERATED:START -->

## Global AI Top 10

Rolling 30-day selection from published RSS stories; score is editorial, not objective.

No published stories yet.

## AI landscape activity (30 days)

![Story coverage by source](assets/providers.svg)
![Topics covered](assets/topics.svg)

Counts represent sampled published stories, not provider performance.

## Latest seven digests

No digests yet.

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

For summaries, set `OPENAI_MODEL` (a model supporting structured outputs) and `OPENAI_API_KEY` through environment secrets. `DIGEST_LANG` defaults to `fr`; use `en` for English. Without the API, links-only digests are produced.

A GitHub Actions workflow runs daily at 06:07 UTC, only commits changed files and identifies machine-generated commits as github-actions[bot]. No empty commits or artificial contribution attribution.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). Suggest sources, report errors, share a learning note, or propose a benchmark.

Code: MIT. Original human-authored text: CC BY 4.0 where rights permit. Third-party publications retain their own rights.
