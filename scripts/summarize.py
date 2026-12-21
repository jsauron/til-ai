import json
import os

from scripts.models import Article, Story


def fallback(articles: list[Article], limit: int) -> list[Story]:
    return [Story((article.id,), impact=article.score) for article in articles[:limit]]


def summarize(articles: list[Article], config: dict, lang: str,
              instructions: str) -> tuple[list[Story], str]:
    model = os.getenv("OPENAI_MODEL")
    if not model or not os.getenv("OPENAI_API_KEY"):
        return fallback(articles, config["max_topics"]), "links-only: API not configured"
    from openai import OpenAI
    from pydantic import BaseModel

    class Item(BaseModel):
        article_ids: list[str]
        summary: str
        why: str
        takeaway: str
        investigate: str
        impact: int

    class Digest(BaseModel):
        stories: list[Item]

    bounded = []
    for item in articles:
        candidate = {"id": item.id, "title": item.title, "source": item.source,
                     "type": item.source_type, "excerpt": item.excerpt, "tags": item.tags}
        if len(json.dumps(bounded + [candidate], ensure_ascii=False)) > config["max_input_chars"]:
            break
        bounded.append(candidate)
    try:
        client = OpenAI(timeout=60, max_retries=1)
        response = client.responses.parse(
            model=model,
            instructions=instructions + f" Output language: {lang}.",
            input=json.dumps(bounded, ensure_ascii=False),
            text_format=Digest,
            max_output_tokens=config["max_output_tokens"],
        )
        parsed = response.output_parsed
        if not parsed:
            raise ValueError("No complete structured response")
        incoming = {item["id"] for item in bounded}
        used: set[str] = set()
        stories: list[Story] = []
        for item in parsed.stories:
            ids = tuple(dict.fromkeys(item.article_ids))
            if not ids or not set(ids) <= incoming or set(ids) & used:
                continue
            if not all((item.summary.strip(), item.why.strip(), item.takeaway.strip())):
                continue
            # The renderer, not the model, exclusively supplies links.
            if any("http://" in s or "https://" in s for s in (
                item.summary, item.why, item.takeaway, item.investigate
            )):
                continue
            used.update(ids)
            stories.append(Story(ids, item.summary, item.why, item.takeaway,
                                 item.investigate, max(0, min(100, item.impact))))
            if len(stories) >= config["max_topics"]:
                break
        return stories, "AI-generated; not manually reviewed"
    except Exception as exc:
        return fallback(articles, config["max_topics"]), f"links-only: {type(exc).__name__}"
