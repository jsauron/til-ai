import re
from dataclasses import replace
from datetime import datetime
from difflib import SequenceMatcher

from scripts.models import Article


def match_term(term: str, text: str) -> bool:
    if term.isalnum() and len(term) <= 5:
        return bool(re.search(rf"\b{re.escape(term)}\b", text))
    return term in text


def normalized_title(title: str) -> str:
    return " ".join(re.findall(r"\w+", title.lower()))


def rank_articles(articles: list[Article], config: dict, seen: set[str],
                  start: datetime, end: datetime) -> list[Article]:
    result = []
    for article in articles:
        if article.url in seen or not start <= article.published <= end:
            continue
        text = f"{article.title} {article.excerpt}".lower()
        if any(match_term(term, text) for term in config["excluded"]):
            continue
        tags = tuple(tag for tag, terms in config["topics"].items()
                     if any(match_term(term, text) for term in terms))
        if not tags:
            continue
        # Transparent heuristic, not a measured estimate of real-world impact.
        novelty = max(0, 10 - int((end - article.published).total_seconds() / 3600 / 4))
        score = min(100, 25 + 9 * len(tags) + 5 * article.weight + novelty
                    + (10 if article.excerpt else 0))
        result.append(replace(article, tags=tags, score=score))
    ranked = sorted(result, key=lambda a: (-a.score, -a.published.timestamp(), a.url))
    unique: list[Article] = []
    for article in ranked:
        if any(article.url == old.url or SequenceMatcher(
            None, normalized_title(article.title), normalized_title(old.title)
        ).ratio() >= 0.88 for old in unique):
            continue
        unique.append(article)
    return unique
