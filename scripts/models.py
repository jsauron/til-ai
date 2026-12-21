from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Article:
    id: str
    title: str
    url: str
    source: str
    source_type: str
    published: datetime
    excerpt: str
    weight: int = 3
    tags: tuple[str, ...] = ()
    score: int = 0


@dataclass(frozen=True)
class Story:
    article_ids: tuple[str, ...]
    summary: str = ""
    why: str = ""
    takeaway: str = ""
    investigate: str = ""
    impact: int = 0
