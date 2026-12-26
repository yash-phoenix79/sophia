"""Deterministic local retrieval over canonical notes (no embeddings, no network).

Scoring is field-weighted TF-IDF. It returns focused, attributable records
(id, path, essence, when-to-use, typed connections) instead of whole files.
"""
from __future__ import annotations

import math
import re
from collections import Counter

from .notes import Note

STOP = set("""a an and are as at be but by can do does for from how i if in into is it its me my of on or our so that the their them then there these this to was we what when where which who why will with you your should would could""".split())
FIELD_WEIGHTS = {"title": 6.0, "aliases": 5.0, "summary": 3.0, "when to use it": 3.0, "essence": 2.0, "common mistakes": 1.0, "how it works": 1.0, "real-world examples": 0.5}


def tokens(text: str) -> list[str]:
    out = []
    for w in re.findall(r"[a-z0-9]+", text.lower()):
        if w in STOP or len(w) < 2:
            continue
        for suffix in ("ing", "ies", "es", "ed", "s"):
            if len(w) > len(suffix) + 3 and w.endswith(suffix):
                w = w[: -len(suffix)] + ("y" if suffix == "ies" else "")
                break
        out.append(w)
    return out


def _fields(note: Note) -> dict[str, str]:
    m = note.meta
    f = {"title": str(m.get("title", "")), "aliases": " ".join(m.get("aliases", [])), "summary": str(m.get("summary", ""))}
    for name in FIELD_WEIGHTS:
        if name not in f:
            f[name] = note.section(name) or ""
    return f


def search(notes: list[Note], query: str, k: int = 3) -> list[tuple[float, Note]]:
    q = tokens(query)
    if not q:
        return []
    docs = {n.id: {name: Counter(tokens(text)) for name, text in _fields(n).items()} for n in notes}
    df = Counter()
    for fields in docs.values():
        vocab = set().union(*fields.values())
        df.update(vocab)
    total = len(notes)
    scored = []
    for n in notes:
        s = 0.0
        for term in set(q):
            if term not in df:
                continue
            idf = math.log(1 + total / df[term])
            for name, weight in FIELD_WEIGHTS.items():
                tf = docs[n.id][name][term]
                if tf:
                    s += weight * idf * (1 + math.log(tf))
        if s > 0:
            scored.append((round(s, 6), n))
    scored.sort(key=lambda x: (-x[0], x[1].id))
    return scored[:k]


def record(note: Note, edges: list[dict], sections: list[str] | None = None) -> dict:
    sections = sections or ["essence", "when to use it"]
    return {
        "id": note.id,
        "title": note.meta.get("title"),
        "path": note.rel,
        "kind": note.meta.get("kind"),
        "status": note.meta.get("status"),
        "evidence": note.meta.get("evidence"),
        "summary": note.meta.get("summary"),
        "sections": {s: note.section(s) for s in sections},
        "connections": [{"predicate": e["predicate"], "target": e["target"], "rationale": e["rationale"]} for e in edges if e["source"] == note.id],
    }
