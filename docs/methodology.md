# How the Top 10 works

[Daily research protocol](daily.md) · [All candidates and scores](ranking.md) · [Implementation](../scripts/priority.py)

The daily briefing covers 24 hours. The dashboard compares the latest 30 UTC calendar dates, including today. It measures editorial priority for AI engineers. The archive is partial, and publication counts reflect coverage.

| Component | Points | Rule |
|---|---:|---|
| Impact | 40 | Multiply the archived editorial score by 0.4. |
| Freshness | 30 | Subtract one point per calendar day from 30. Yesterday earns 29, day 29 earns 1. |
| Engineering fit | 20 | Use the single highest matching tier below. |
| Evidence | 10 | Use the source category below. |

For example, a two-day-old RAG preprint with editorial impact 85 earns 34 + 28 + 20 + 7 = **89/100**. A score is a reading priority. It gives no probability that a claim is true.

## Editorial judgment

Historical ratings are preserved. For new entries add up reach (0–40), magnitude of the change (0–40) and urgency of a decision (0–20). Use the midpoint for one team, a measurable workflow change and a decision this quarter respectively. Reserve maxima for broad adoption or exposure, a fundamental change in capability or constraints and immediate action. Use zero for unsupported effects. Explain the decision and uncertainty in the briefing.

## Engineering fit

- 20 for AGI, agents, AI coding, evaluations, fine-tuning, inference, LLM operations, LLMs or RAG.
- 16 for governance, infrastructure, multimodal systems, open weights, research, security or world models.
- 12 for other covered topics.

One relevant tag suffices. Apply the [AGI criteria](agi.md) before tagging.

## Evidence

Independent replication earns 10, peer review or a regulator statement 9, an official announcement 8, a preprint or research note 7, a case study or news report 5, opinion 1 and missing classification 0. These editorial weights reflect provenance. An official release establishes what was announced. Performance claims still require independent evaluation.

## Selection

Break ties by newest date, higher impact contribution and ascending URL. Keep the highest eligible story per event and at most two per source group. Google and Google DeepMind share a group, as do arXiv categories. This limits the influence of a publication channel even when independent teams publish there. Keep fewer than ten if necessary. The audit shows every candidate, including displaced stories.
