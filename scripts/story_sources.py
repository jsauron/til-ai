"""Check source links and handle the field shift seen in the 2026-12-24 Drive edition."""
import re
from urllib.parse import urlsplit


def valid_source(url):
    if not isinstance(url, str) or re.search(r'[\s<>\\\x00-\x1f]', url):
        return False
    try:
        link = urlsplit(url)
        return bool(link.scheme == "https" and link.hostname and link.username is None
                    and link.port != 0)
    except ValueError:
        return False


def validate_sources(markdown):
    """Allow internal document links, but never in a direct-source slot."""
    for number, line in enumerate(markdown.splitlines(), 1):
        for match in re.finditer(r"\[([^\[\]\n]*)\]\(", line):
            label = match.group(1).strip().casefold()
            target, closing, _ = line[match.end():].partition(")")
            internal = re.fullmatch(r"(?:[./\w-]+\.md)?(?:#[\w-]+)?", target)
            if closing and (valid_source(target) or (label != "source directe" and target and internal)):
                continue
            raise ValueError(f"Lien de source invalide à la ligne {number}")


def repair_shifted_digest(markdown, rows):
    """Restore an action stored as a URL only for a complete, unambiguous legacy block."""
    lines = markdown.split("\n")
    marker = " · [Source directe]("
    action = "**À tester** — "
    for row in rows:
        title = "### " + row["title"]
        if lines.count(title) != 1 or not row["entities"] or not row["tags"]:
            continue
        i = lines.index(title)
        block = lines[i:i + 9]
        if len(block) != 9 or any(block[n] for n in (1, 3, 5, 7)):
            continue
        source, sep, misplaced = block[2].partition(marker)
        if not sep or not source.startswith(f'[{row["source"]}]({row["url"]}) · '):
            continue
        if (block[4] != ",".join(row["entities"])
                or block[8] != " ".join(f"`{tag}`" for tag in row["tags"])
                or not block[6].startswith(action) or not block[6][len(action):].strip()
                or " " not in misplaced
                or not re.fullmatch(r"[^\W\d_][^()\[\]<>:/]+\.\)", misplaced)):
            continue
        lines[i + 2] = source
        lines[i + 4] = block[6][len(action):]
        lines[i + 6] = action + misplaced[:-1]
    return "\n".join(lines)
