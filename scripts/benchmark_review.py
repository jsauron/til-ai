"""Validate explicit, protocol-scoped observations from the daily envelope."""
import re
from datetime import date
from math import isfinite
from urllib.parse import urlsplit

from scripts.references import check

# Publication dates of the exact source versions, independent of the review date.
PUBLISHED = {
    "https://arxiv.org/html/2106.09685v2": "2021-10-16",
    "https://arxiv.org/html/2612.30020v1": "2026-12-18",
    "https://arxiv.org/html/2412.19437v1": "2024-12-27",
}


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
        name = {"adaptation-study": "adaptation", "adaptation": "lora"}.get(topic, topic)
        studies = registry.get(name, [])
        # Archives and the current study may share a domain, never a unit conversion.
        if panel and item["protocol"] != panel["subtitle"]:
            panel = None
        base = panel or next((s for s in studies if s["protocol"] == item["protocol"]), None)
        check(base, "Catégorie ou protocole inconnu")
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
            study = next((s for s in studies if s["url"] == url and s["protocol"] == protocol), None)
            if study and study.get("live"):
                check(study["checked"] < key and published == key and study["lab"] == lab
                      and names.issuperset(r[0] for r in study["rows"]),
                      "Relevé en ligne incomplet ou dupliqué")
                study.update(rows=rows, checked=key, date=key)
                # The former ten-model cohort can grow when a new configuration enters.
                # Retain the previous snapshots and keep today's note accurate.
                if url == "https://artificialanalysis.ai/leaderboards/models" and "note" in study:
                    study["note"] = study["note"].replace(
                        "les dix premiers modèles du tableau « Current » par indice le jour du relevé",
                        "les configurations déjà suivies et les nouvelles entrées parmi les premières "
                        "de l’indice du tableau « Current », revérifiées le jour du relevé")
            elif study:
                check(study["checked"] < key and study["date"] == published and study["lab"] == lab
                      and study["protocol"] == protocol and names.issuperset(r[0] for r in study["rows"]),
                      "Étude tronquée, redatée ou dupliquée")
                study.update(rows=rows, checked=key)
            else:
                extra = {k: base[k] for k in ("unit", "lower_is_better") if k in base}
                studies.append(dict(title=base.get("title", "Finetuning"), protocol=protocol,
                                    date=published, lab=lab, url=url, rows=rows, checked=key, **extra))


def coverage(current, registry, obj, day):
    done = {k: current["verified"].get(k) == str(day) for k in current["panels"]}
    for topic, studies in registry.items():
        latest = max(studies, key=lambda s: s["date"])
        slot = {"adaptation": "adaptation-study", "lora": "adaptation"}.get(topic, topic)
        done[slot] = latest["checked"] == str(day)
    gaps = obj.get("benchmark_gaps", {})
    missing = {k for k in done if not done[k]}
    check(isinstance(gaps, dict) and gaps.keys() <= missing and all(map(label, gaps.values())),
          "Lacunes incohérentes")
    check(any(done.values()) or gaps.keys() == missing, "Aucun contrôle et bilan incomplet")
    return {k: gaps.get(k, "Contrôle absent du bulletin") for k in sorted(missing)}


def validate_pair(registry):
    """Keep the time comparison on exactly the same live cohort as the index."""
    pair = [next((s for s in registry.get(topic, []) if s.get("live")), None)
            for topic in ("llm", "speed")]
    if not any(pair):
        return
    check(all(pair), "Comparaison de temps sans indice associé")
    index, duration = pair
    check(index["url"] == duration["url"]
          and {n for n, _ in index["rows"]} == {n for n, _ in duration["rows"]},
          "Les sélections de l’indice et des durées diffèrent")
    check(duration.get("unit") == " min" and duration.get("lower_is_better") is True
          and all(number(t) and t > 0 for _, t in duration["rows"]), "Durée invalide")
