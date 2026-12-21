import hashlib
import html
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from scripts.models import Article


class PlainText(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.hidden = 0

    def handle_starttag(self, tag: str, attrs: list) -> None:
        if tag in {"script", "style"}:
            self.hidden += 1

    def handle_endtag(self, tag: str) -> None:
        if tag in {"script", "style"}:
            self.hidden = max(0, self.hidden - 1)

    def handle_data(self, data: str) -> None:
        if not self.hidden:
            self.parts.append(data)


def clean_text(value: str, limit: int = 2400) -> str:
    parser = PlainText()
    parser.feed(value)
    return re.sub(r"\s+", " ", " ".join(parser.parts)).strip()[:limit]


def canonical_url(value: str) -> str:
    try:
        parts = urlsplit(html.unescape(value.strip()))
        if parts.scheme not in {"https", "http"} or not parts.hostname or parts.username:
            return ""
        if any(c in value for c in ("\n", "\r", "<", ">", " ")):
            return ""
        query = urlencode(sorted(
            (k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True)
            if not k.lower().startswith("utm_") and k.lower() not in {"fbclid", "gclid"}
        ))
        path = parts.path.rstrip("/") or "/"
        return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), path, query, ""))
    except ValueError:
        return ""


def parse_date(value: str) -> datetime | None:
    try:
        try:
            dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            dt = parsedate_to_datetime(value)
        return dt.replace(tzinfo=UTC) if dt.tzinfo is None else dt.astimezone(UTC)
    except (ValueError, TypeError, OverflowError):
        return None


def fixture_entries(payload: bytes) -> list[dict]:
    """Minimal RSS parser for trusted, local fixture testing only."""
    from xml.etree import ElementTree

    root = ElementTree.fromstring(payload)
    return [{"title": item.findtext("title", ""),
             "link": item.findtext("link", ""),
             "published": item.findtext("pubDate", ""),
             "summary": item.findtext("description", "")}
            for item in root.findall("./channel/item")]


def parse_entries(payload: bytes, source: dict) -> list[Article]:
    try:
        import feedparser
    except ModuleNotFoundError:
        if source["type"] != "synthetic":
            raise
        entries = fixture_entries(payload)
    else:
        feed = feedparser.parse(payload)
        if feed.bozo and not feed.entries:
            raise ValueError("Invalid or empty feed")
        entries = feed.entries
    articles = []
    for entry in entries:
        title = clean_text(entry.get("title", ""), 350)
        url = canonical_url(entry.get("link", ""))
        date = parse_date(entry.get("published", "") or entry.get("updated", ""))
        if not (title and url and date):
            continue
        excerpt = clean_text(entry.get("summary", "") or entry.get("description", ""))
        article_id = hashlib.sha256(url.encode()).hexdigest()[:16]
        articles.append(Article(article_id, title, url, source["name"], source["type"],
                                date, excerpt, source.get("weight", 3)))
    return articles


def fetch_all(sources: list[dict], max_bytes: int) -> tuple[list[Article], dict[str, str]]:
    import httpx

    def fetch(source: dict) -> tuple[str, list[Article], str]:
        try:
            with httpx.Client(timeout=20, follow_redirects=True,
                              headers={"User-Agent": "til-ai/0.1 (public RSS reader)"}) as client:
                with client.stream("GET", source["url"]) as response:
                    response.raise_for_status()
                    payload = bytearray()
                    for chunk in response.iter_bytes():
                        payload.extend(chunk)
                        if len(payload) > max_bytes:
                            raise ValueError("Feed exceeds configured size cap")
            articles = parse_entries(bytes(payload), source)
            return source["name"], articles, f"ok ({len(articles)} entries)"
        except Exception as exc:
            return source["name"], [], f"error ({type(exc).__name__})"

    articles, status = [], {}
    with ThreadPoolExecutor(max_workers=5) as executor:
        for name, entries, result in executor.map(fetch, sources):
            articles.extend(entries)
            status[name] = result
    return articles, status
