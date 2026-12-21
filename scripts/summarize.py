import json
from pathlib import Path

from scripts.models import Article, Story


def fallback(articles: list[Article], limit: int) -> list[Story]:
    return [Story((article.id,), impact=article.score) for article in articles[:limit]]


def review(path: Path, articles: list[Article], limit: int) -> list[Story]:
    allowed = {a.id for a in articles}
    stories = []
    for row in json.loads(path.read_text())["stories"]:
        ids = tuple(row["article_ids"])
        if not ids or not set(ids) <= allowed or len(set(ids)) != len(ids):
            raise ValueError("Unknown or repeated source")
        allowed.difference_update(ids)
        fields = [row[k] for k in ("summary", "why", "takeaway", "investigate")]
        if not all(isinstance(s, str) and s.strip() and "://" not in s for s in fields):
            raise ValueError("Expected plain text without links")
        score = row["impact"]
        if type(score) is not int or not 0 <= score <= 100:
            raise ValueError("Invalid impact")
        stories.append(Story(ids, *fields, score))
    if len(stories) > limit:
        raise ValueError("Too many stories")
    return stories
