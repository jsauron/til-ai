# Methodology

Public RSS/Atom only. Sources are configured in sources.yaml and labeled official, community, engineering, preprint or aggregator. Third-party feeds may fail or lag; no source is silently treated as verified. Dates are normalized to UTC; undated entries are skipped. The normal window is 36 hours, with up to 7 days of catch-up after a successful publication.

URL normalization, title similarity and topic filters remove duplicates and unwanted cryptocurrency exchange coverage. A transparent relevance heuristic ranks candidates. The optional OpenAI pass clusters related IDs, summarizes excerpts in its own words and proposes investigations. Its structured output is checked against supplied IDs; the renderer supplies the links. The score is editorial, not a measured fact. The Top 10 is a rolling 30-day recency-adjusted list of published stories.

Feed excerpts may lack essential context. Automated analyses are unreviewed and may be incorrect; primary evidence and independent replication matter. Preprints are not treated as independently validated. If generation fails, the output is explicitly links-only. No model-generated links are accepted. No full articles are scraped.

Only selected URLs are recorded as published. Re-running an already published day does not make another digest. No relevant stories means no publication. The scheduled job serializes executions. The separate index job runs after human changes to keep TIL links current.

The AI receives no credentials, tools or write access. Output is bounded; input length, candidate count and retries are capped. RSS content is untrusted. Never put secrets in the repository.
