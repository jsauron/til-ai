# Methodology

Public RSS/Atom only. Sources are configured in sources.yaml and labeled official, community, engineering, preprint or aggregator. Third-party feeds may fail or lag; no source is silently treated as verified. Dates are normalized to UTC; undated entries are skipped. The normal window is 36 hours, with up to 7 days of catch-up after a successful publication.

URL normalization, title similarity and topic filters remove duplicates and unwanted cryptocurrency exchange coverage. A transparent relevance heuristic ranks candidates. The Codex review clusters related IDs, summarizes excerpts in its own words and proposes investigations. Its structured output is checked against supplied IDs; the renderer supplies the links. The score is editorial, not a measured fact. The Top 10 is a rolling 30-day recency-adjusted list of published stories.

Feed excerpts may lack essential context. Automated analyses are unreviewed and may be incorrect; primary evidence and independent replication matter. Preprints are not treated as independently validated. If generation fails, the output is explicitly links-only. No model-generated links are accepted. No full articles are scraped.

Only selected URLs are recorded as published. Re-running an already published day does not make another digest. No relevant stories means no publication. 

## Local Codex workflow

Run `python3.12 -m scripts.main --export` to print ranked candidates after feed diagnostics. Follow prompts/digest.md. Save a temporary JSON object outside the repository with a stories array. Each entry contains article_ids (array of candidate IDs), summary, why, takeaway, investigate (plain text without URLs) and impact (integer 0–100).

Preview with `python3.12 -m scripts.main --review /tmp/til-review.json --dry-run`, then repeat without --dry-run. Candidates are fetched again and unknown IDs abort publication. Use --lang en for English labels. Without a review the CLI renders links only. Run `python3.12 -m scripts.main --index-only` to refresh charts. No hosted runner or external model API is required.
