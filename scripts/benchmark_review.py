"""Validate explicit, protocol-scoped observations from the daily envelope."""
from datetime import date
from math import isfinite
import re
from urllib.parse import urlsplit

from scripts.comparisons import PUBLISHED
from scripts.references import check


def label(value):
    return isinstance(value, str) and re.fullmatch(r"[^<>|\[\]\x00-\x1f]{1,250}", value) and value.strip()


def number(value):
    return type(value) in (float, int) and isfinite(value)


def apply_updates(current, registry, obj, day, verified):
    entries = obj.get("benchmark_updates", [])
    check(isinstance(entries, list), "Liste de mesures attendue")
    key = str(day)
    for item in entries:
        check(isinstance(item, dict) and item.get("verified") == key, "Contrôle hors édition")
        topic, url = item["topic"], item["source"]
        parsed = urlsplit(url)
        check(parsed.scheme == "https" and parsed.hostname and not parsed.username
              and not re.search(r"[\s()<>]", url), "URL invalide")
        panel = current["panels"].get(topic)
        name = "adaptation" if topic == "adaptation-study" else topic
        studies = registry.get(name)
        check(panel or studies, "Catégorie inconnue")
        base = panel or studies[0]
        protocol = base["subtitle" if panel else "protocol"]
        check(item["protocol"] == protocol, "Protocole différent")
        rows = item["rows"]
        check(isinstance(rows, list) and len(rows) >= 2, "Tableau incomplet")
        names = set()
        for row in rows:
            check(isinstance(row, list) and len(row) == (3 if panel else 2)
                  and label(row[0]) and row[0] not in names, "Ligne incorrecte ou doublon")
            names.add(row[0])
            check(number(row[1]) and (row[1] > 0 if topic == "speed" else 0 <= row[1] <= 100),
                  "Score hors limites")
            if topic == "rag":
                check(number(row[2]) and 0 <= row[2] <= 100 - row[1], "Gain invalide")
            elif panel:
                unit = {"agi": "$", "adaptation": "M"}.get(topic)
                check((label(row[2]) and row[2].endswith(unit)) if unit else row[2] == "",
                      "Unité incorrecte")
        live = topic == "agi" and url == "https://arcprize.org/leaderboard"
        published = None if live else item["date"]
        if not live:
            check(date.fromisoformat(published) <= day and PUBLISHED.get(url, published) == published,
                  "Publication incohérente")
        if panel:
            check(topic not in verified and label(item["note"]), "Contrôle en double ou note invalide")
            previous = panel.get("published") or PUBLISHED.get(panel["source"])
            check(not previous or live or published >= previous, "Source plus ancienne")
            if url == panel["source"]:
                check((live or previous == published) and names.issuperset(r[0] for r in panel["rows"]),
                      "Série tronquée ou redatée")
            panel.update(rows=rows, source=url, note=item["note"], published=published)
            verified.add(topic)
        else:
            lab = item["lab"]
            check(label(lab), "Auteur absent")
            study = next((s for s in studies if s["url"] == url), None)
            if study:
                check(study["checked"] < key and study["date"] == published and study["lab"] == lab
                      and study["protocol"] == protocol and names.issuperset(r[0] for r in study["rows"]),
                      "Étude tronquée, redatée ou dupliquée")
                study.update(rows=rows, checked=key)
            else:
                studies.append(dict(title=base["title"], protocol=protocol, date=published,
                                    lab=lab, url=url, rows=rows, checked=key))


def coverage(current, registry, obj, day):
    done = {k: current["verified"].get(k) == str(day) for k in current["panels"]}
    for topic, studies in registry.items():
        latest = max(studies, key=lambda s: s["date"])
        done["adaptation-study" if topic == "adaptation" else topic] = latest["checked"] == str(day)
    gaps = obj.get("benchmark_gaps", {})
    missing = {k for k in done if not done[k]}
    check(isinstance(gaps, dict) and gaps.keys() <= missing and all(map(label, gaps.values())),
          "Lacunes incohérentes")
    check(any(done.values()) or gaps.keys() == missing, "Aucun contrôle et bilan incomplet")
    return {k: gaps.get(k, "Contrôle absent du bulletin") for k in sorted(missing)}
