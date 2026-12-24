"""LAB-01 et LAB-02. Python 3.12+, données et calculs locaux."""

import argparse
import json
import math
import re
from collections import Counter
from datetime import date
from itertools import pairwise
from pathlib import Path
from statistics import mean
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
K = 3
WINDOW = 32
OVERLAP = 10
STOP = set(
    "a à au aux le la les l de du des d ce cet cette ces un une que quel quels quelle quelles "
    "en et ou par pour sur se je mon mes ma il est les sont qui dois combien puis".split()
)


def tokens(text):
    return re.findall(r"\w+", text.casefold())


def terms(words):
    return [w for w in words if w not in STOP]


def windows(words, overlap=0):
    for i in range(0, len(words), WINDOW - overlap):
        yield words[i : i + WINDOW]
        if i + WINDOW >= len(words):
            break


def split_doc(paragraphs, mode):
    if mode == "section":
        for p in paragraphs:
            yield from windows(tokens(p))
    else:
        yield from windows(tokens(" ".join(paragraphs)), OVERLAP if mode == "overlap" else 0)


def rank(scores):
    # Même ordre sur les architectures CPU en cas d'arrondis au voisinage d'une égalité.
    return sorted(
        (key for key in scores if scores[key] > 1e-10),
        key=lambda key: (-round(scores[key], 10), key),
    )


def document_frequency(index):
    return Counter(term for doc in index.values() for term in sorted(set(doc)))


def bm25(index, query):
    frequencies = document_frequency(index)
    n = len(index)
    avg = mean(map(len, index.values()))
    scores = {}
    for key, doc in index.items():
        bag = Counter(doc)
        norm = 1.2 * (0.25 + 0.75 * len(doc) / avg)
        scores[key] = sum(
            math.log((n + 1) / (frequencies[t] + 0.5)) * 2.2 * bag[t] / (bag[t] + norm)
            for t in sorted(set(query))
        )
    return rank(scores)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def unit(v):
    norm = math.sqrt(dot(v, v)) or 1
    return [x / norm for x in v]


def eigenpairs(matrix):
    """Jacobi symétrique sur une petite matrice de Gram, sans dépendance BLAS."""
    n = len(matrix)
    vectors = [[float(i == j) for i in range(n)] for j in range(n)]
    for _ in range(50):
        if max(abs(matrix[i][j]) for i in range(n) for j in range(i)) < 1e-11:
            return sorted(((matrix[i][i], vectors[i]) for i in range(n)), reverse=True)
        for i in range(n):
            for j in range(i):
                cross = matrix[i][j]
                if abs(cross) < 1e-13:
                    continue
                tau = (matrix[j][j] - matrix[i][i]) / (2 * cross)
                t = math.copysign(1 / (abs(tau) + math.hypot(1, tau)), tau)
                c = 1 / math.hypot(1, t)
                s = c * t
                for rows in (matrix, vectors):
                    for k in range(n):
                        a, b = rows[i][k], rows[j][k]
                        rows[i][k], rows[j][k] = c * a - s * b, s * a + c * b
                for row in matrix:
                    a, b = row[i], row[j]
                    row[i], row[j] = c * a - s * b, s * a + c * b
    raise ArithmeticError("Décomposition LSA non convergente")


def lsa_ranker(index, dimensions=12):
    """Projection TF-IDF tronquée. Les questions ne participent pas à l'apprentissage."""
    df = document_frequency(index)
    vocabulary = sorted(df)
    keys = sorted(index)

    def tfidf(doc):
        bag = Counter(doc)
        return unit([bag[w] * (1 + math.log((1 + len(index)) / (1 + df[w]))) for w in vocabulary])

    x = [tfidf(index[key]) for key in keys]
    gram = [[dot(a, b) for b in x] for a in x]
    axes = [(math.sqrt(e), u) for e, u in eigenpairs(gram)[:dimensions] if e > 1e-10]
    dense = [unit([s * u[i] for s, u in axes]) for i in range(len(x))]

    def retrieve(query):
        q = tfidf(query)
        xq = [dot(row, q) for row in x]
        embedded = unit([dot(u, xq) / s for s, u in axes])
        return rank({key: dot(embedded, dense[i]) for i, key in enumerate(keys)})

    return retrieve


def fusion(*rankings):
    scores = Counter()
    for order in rankings:
        for i, key in enumerate(order, 1):
            scores[key] += 1 / (60 + i)
    return scores


def rerank(index, question, scores):
    """Réordonne les huit premiers candidats par couverture et proximité lexicale."""
    candidates = rank(scores)[:8]
    words = set(question)
    pairs = set(pairwise(question))
    peak = max(scores.values(), default=1)
    return rank(
        {
            key: 0.50 * len(words.intersection(index[key])) / max(len(words), 1)
            + 0.30 * len(pairs.intersection(pairwise(index[key]))) / max(len(pairs), 1)
            + 0.20 * scores[key] / peak
            for key in candidates
        }
    )


def metrics(parents, evidence):
    # Un doublon consomme sa place dans le top K sans apporter de nouveau gain.
    hits = [
        i for i, key in enumerate(parents[:K], 1) if key in evidence and key not in parents[: i - 1]
    ]
    ideal = sum(1 / math.log2(i + 1) for i in range(1, min(K, len(evidence)) + 1))
    return {
        "recall": len(hits) / len(evidence),
        "mrr": 1 / hits[0] if hits else 0,
        "ndcg": sum(1 / math.log2(i + 1) for i in hits) / ideal,
    }


def contains(words, excerpt):
    return any(words[i : i + len(excerpt)] == excerpt for i in range(len(words)))


def aggregate(key, label, samples):
    return {
        "id": key,
        "label": label,
        **{m: round(mean(s[m] for s in samples), 6) for m in samples[0]},
    }


def lab01(corpus, cases):
    index = {key: terms(tokens(" ".join(paras))) for key, paras in corpus.items()}
    dense = lsa_ranker(index)
    labels = {"bm25": "BM25", "lsa": "LSA", "rrf": "RRF", "rerank": "RRF + réordonnancement"}
    samples = {key: [] for key in labels}
    for query, evidence in cases:
        lexical, semantic = bm25(index, query), dense(query)
        scores = fusion(lexical, semantic)
        orders = [lexical, semantic, rank(scores), rerank(index, query, scores)]
        for key, order in zip(labels, orders, strict=True):
            samples[key].append(metrics(order, evidence))
    return [aggregate(key, labels[key], sample) for key, sample in samples.items()]


def lab02(corpus, cases):
    rows = []
    for mode, label in [
        ("fixed", "Fenêtres fixes"),
        ("overlap", "Chevauchement"),
        ("section", "Paragraphes"),
    ]:
        passages = {
            (doc, i): words
            for doc, paragraphs in corpus.items()
            for i, words in enumerate(split_doc(paragraphs, mode))
        }
        index = {key: terms(words) for key, words in passages.items()}
        samples = []
        for query, evidence in cases:
            top = bm25(index, query)[:K]
            sample = metrics([doc for doc, _ in top], evidence)
            sample["coverage"] = mean(
                any(doc == key[0] and contains(passages[key], span) for key in top)
                for doc, span in evidence.items()
            )
            samples.append(sample)
        rows.append(
            {
                **aggregate(mode, label, samples),
                "chunks": len(index),
                "tokens": sum(map(len, passages.values())),
            }
        )
    return rows


def verify_source(item):
    """Chaque passage et URL doivent coexister dans la section sélectionnée de l’archive."""
    day = date.fromisoformat(item["edition"])
    bulletin = ROOT.parent / "digests" / day.strftime("%Y/%m/%Y-%m-%d.md")
    lines = bulletin.read_text(encoding="utf-8").splitlines()
    title = item["title"]
    headings = [i for i, line in enumerate(lines) if line.startswith("#") and title in line]
    if not title or len(headings) != 1:
        raise ValueError(f"Rubrique introuvable ou ambiguë dans {bulletin}: {title}")
    start = headings[0]
    depth = len(lines[start].split(" ", 1)[0])
    end = next(
        (i for i in range(start + 1, len(lines)) if re.match(r"^#{1,%d} " % depth, lines[i])),
        len(lines),
    )
    section = lines[start:end]
    if not item["urls"] or not item["paragraphs"]:
        raise ValueError(f"Source vide pour {title}")
    for url in item["urls"]:
        link = urlsplit(url)
        if (
            link.scheme != "https"
            or not link.hostname
            or re.search(r"[\s<>]", url)
            or not any(f"]({url})" in line for line in section)
        ):
            raise ValueError(f"URL hors rubrique ou invalide pour {title}")
    for paragraph in item["paragraphs"]:
        if not paragraph.strip() or not any(paragraph in line for line in section):
            raise ValueError(f"Texte non conforme au bulletin pour {title}")


def snapshot():
    entries = json.loads((ROOT / "corpus.json").read_text(encoding="utf-8"))
    for item in entries.values():
        verify_source(item)
    return entries


def load_cases(entries=None):
    if entries is None:
        entries = snapshot()
    corpus = {key: [entry["title"], *entry["paragraphs"]] for key, entry in entries.items()}
    annotations = json.loads((ROOT / "questions.json").read_text(encoding="utf-8"))
    cases = []
    for item in annotations:
        evidence = {doc: tokens(span) for doc, span in item["evidence"].items()}
        if not evidence or not item["question"].strip():
            raise ValueError(item)
        for doc, span in evidence.items():
            if not span or not any(item["evidence"][doc] in p for p in corpus[doc]):
                raise ValueError(f"Preuve introuvable dans {doc}")
        cases.append((terms(tokens(item["question"])), evidence))
    return corpus, cases


def reports():
    entries = snapshot()
    corpus, cases = load_cases(entries)
    for lab, directory, experiment in [
        ("LAB-01", "001-hybrid-retrieval", lab01),
        ("LAB-02", "002-chunking-strategies", lab02),
    ]:
        report = {
            "lab": lab,
            "snapshot": max(i["edition"] for i in entries.values()),
            "evidence_count": sum(len(spans) for _, spans in cases),
            "k": K,
            "queries": len(cases),
            "documents": len(corpus),
            "rows": experiment(corpus, cases),
        }
        yield ROOT / directory / "results" / "metrics.json", report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Comparer les mesures sans écrire")
    args = parser.parse_args()
    for path, report in reports():
        output = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != output:
                raise SystemExit(f"Mesures absentes ou périmées dans {path}")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(output, encoding="utf-8")
        print(f"{report['lab']} · {len(report['rows'])} méthodes, {report['queries']} questions")


if __name__ == "__main__":
    main()
