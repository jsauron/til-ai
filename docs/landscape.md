# Frontier AI landscape

This is a categorical map, not an AGI progress score or provider ranking.

| Area | Providers and projects to monitor | Observable dimensions |
|---|---|---|
| Frontier models | OpenAI, Anthropic, Google DeepMind, xAI | Reasoning, tool use, multimodality |
| Open weights | Meta, Mistral, Qwen, DeepSeek | Licensing, inference efficiency, evaluations |
| Developer tools | Codex, Claude Code, Cursor, GitHub Copilot | Repository tasks, tool use, reliability |
| Agents | MCP, A2A, orchestration frameworks | Autonomy, permissions, long-horizon tasks |
| Inference | vLLM, Ollama, NVIDIA | Throughput, latency, cost |
| Knowledge systems | RAG, reranking, GraphRAG | Retrieval quality, groundedness |
| Safety and evaluation | Benchmark and research communities | Reproducibility, reliability, security |

## Model registry

Add a row only after verifying official documentation; unknown fields remain unknown. No model capability or pricing is inferred from media coverage.

| Provider | Model | Release date | Modalities | Access | Context | Pricing | Evidence |
|---|---|---|---|---|---|---|---|

The daily dashboard measures the selected publications; it does not measure progress toward AGI.

## Research map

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
