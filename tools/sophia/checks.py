"""Deterministic repository integrity checks. Cannot establish truth; see REVIEW in NOTE_STANDARD."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from . import jsonschema_lite
from .notes import CASE_TYPE_RE, FrontmatterError, Note, load_note, local_links, normalize_heading, parse_frontmatter, unit_paths

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".obsidian"}
TEXT_SUFFIXES = {".md", ".json", ".py", ".yml", ".yaml", ".txt", ".base", ".mmd"}
SECRET_PATTERNS = {
    "aws-access-key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "private-key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "github-token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b"),
    "email-address": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b"),
}


@dataclass(frozen=True, order=True)
class Issue:
    path: str
    code: str
    message: str

    def __str__(self) -> str:
        return f"{self.path}: [{self.code}] {self.message}"


def load_config(root: Path) -> tuple[dict, dict, dict]:
    schemas = root / "schemas"
    schema = json.loads((schemas / "knowledge-unit.schema.json").read_text(encoding="utf-8"))
    vocab = json.loads((schemas / "relationship-vocabulary.json").read_text(encoding="utf-8"))["predicates"]
    sections = json.loads((schemas / "note-sections.json").read_text(encoding="utf-8"))
    return schema, vocab, sections


def iter_repo_files(root: Path, suffixes: set[str]):
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.suffix in suffixes and not (set(p.relative_to(root).parts) & SKIP_DIRS):
            if p.relative_to(root).parts[:2] == ("tests", "fixtures"):
                continue
            yield p


def load_units(root: Path) -> tuple[list[Note], list[Issue]]:
    notes, issues = [], []
    for path in unit_paths(root):
        rel = path.relative_to(root).as_posix()
        try:
            note = load_note(root, path)
        except FrontmatterError as e:
            issues.append(Issue(rel, "frontmatter", str(e)))
            continue
        if not note.meta:
            issues.append(Issue(rel, "frontmatter", "missing YAML frontmatter"))
            continue
        notes.append(note)
    return notes, issues


def profile_for(kind: str, sections_cfg: dict) -> tuple[str, dict] | tuple[None, None]:
    for name, prof in sections_cfg["profiles"].items():
        if kind in prof["applies_to"]:
            return name, prof
    return None, None


def check_note_structure(note: Note, sections_cfg: dict) -> list[Issue]:
    issues = []
    _, prof = profile_for(str(note.meta.get("kind", "")), sections_cfg)
    if not prof:
        return issues  # schema check reports the bad kind
    headings = [normalize_heading(h) for h, _ in note.sections]
    positions = []
    for req in prof["required"]:
        if req not in headings:
            issues.append(Issue(note.rel, "section-missing", f"required section '## {req.capitalize()}' is missing"))
            continue
        positions.append((headings.index(req), req))
        text = note.section(req) or ""
        if len(text) < sections_cfg["min_section_chars"]:
            issues.append(Issue(note.rel, "section-empty", f"section '{req}' has under {sections_cfg['min_section_chars']} characters"))
    order = [req for _, req in sorted(positions)]
    expected = [req for req in prof["required"] if req in order]
    if order != expected:
        issues.append(Issue(note.rel, "section-order", f"required sections out of order: {order}"))
    case = note.section("case study")
    if "case study" in prof["required"] and case is not None:
        first = next((ln.strip() for ln in case.split("\n") if ln.strip()), "")
        m = CASE_TYPE_RE.match(first)
        if not m:
            issues.append(Issue(note.rel, "case-type", "case study must start with '**Case type:** documented|synthetic|interpretation'"))
        elif m.group(1) in {"documented", "interpretation"} and not re.search(r"\]\(https?://", case):
            issues.append(Issue(note.rel, "case-source", f"a {m.group(1)} case study must link at least one external source"))
    sources = note.section("sources") or ""
    if "sources" in prof["required"] and not re.search(r"\]\(https?://", sources):
        issues.append(Issue(note.rel, "sources", "sources section must link at least one external source"))
    return issues


def check_connections(notes: list[Note], vocab: dict, sections_cfg: dict, root: Path) -> tuple[list[Issue], list[dict]]:
    by_path = {n.path.resolve(): n for n in notes}
    issues, edges = [], []
    for note in notes:
        parsed, bad = note.connections()
        for line in bad:
            issues.append(Issue(note.rel, "connection-format", f"unparseable connection bullet: {line[:90]}"))
        seen = set()
        for c in parsed:
            if c.predicate not in vocab:
                issues.append(Issue(note.rel, "predicate", f"unknown predicate '{c.predicate}'"))
                continue
            target_path = (note.path.parent / c.target).resolve()
            target = by_path.get(target_path)
            if target is None:
                issues.append(Issue(note.rel, "connection-target", f"'{c.target}' is not a knowledge unit"))
                continue
            if target.id == note.id:
                issues.append(Issue(note.rel, "self-reference", f"'{c.predicate}' points to itself"))
                continue
            key = (c.predicate, target.id)
            if key in seen:
                issues.append(Issue(note.rel, "duplicate-relation", f"duplicate '{c.predicate} {target.id}'"))
                continue
            seen.add(key)
            if len(c.rationale) < sections_cfg["min_rationale_chars"]:
                issues.append(Issue(note.rel, "rationale", f"rationale for '{c.predicate} {target.id}' is too short"))
            edges.append({"source": note.id, "predicate": c.predicate, "target": target.id, "class": vocab[c.predicate]["class"], "rationale": c.rationale})
        if len(seen) < sections_cfg["min_connections"]:
            issues.append(Issue(note.rel, "connections-min", f"has {len(seen)} valid typed connection(s); minimum is {sections_cfg['min_connections']}"))
    return issues, edges


def find_cycles(edges: list[dict], vocab: dict) -> list[list[str]]:
    """Cycles among acyclic predicates (requires, specializes, part-of, supersedes), per predicate."""
    cycles = []
    for pred, spec in sorted(vocab.items()):
        if not spec.get("acyclic"):
            continue
        graph: dict[str, list[str]] = {}
        for e in edges:
            if e["predicate"] == pred:
                graph.setdefault(e["source"], []).append(e["target"])
        state: dict[str, int] = {}
        stack: list[str] = []

        def visit(node: str):
            state[node] = 1
            stack.append(node)
            for nxt in sorted(graph.get(node, [])):
                if state.get(nxt) == 1:
                    cycles.append([pred] + stack[stack.index(nxt):] + [nxt])
                elif state.get(nxt) is None:
                    visit(nxt)
            stack.pop()
            state[node] = 2

        for n in sorted(graph):
            if n not in state:
                visit(n)
    return cycles


def check_links(root: Path) -> list[Issue]:
    issues = []
    for p in iter_repo_files(root, {".md"}):
        if p.relative_to(root).parts[0] == "templates":
            continue  # templates hold placeholder links by design
        text = p.read_text(encoding="utf-8")
        _, body = (None, text)
        try:
            _, body = parse_frontmatter(text)
        except FrontmatterError:
            pass
        for target in local_links(body):
            if not (p.parent / target).exists():
                issues.append(Issue(p.relative_to(root).as_posix(), "broken-link", f"relative link target does not exist: {target}"))
    return issues


def check_secrets(root: Path) -> list[Issue]:
    issues = []
    for p in iter_repo_files(root, TEXT_SUFFIXES):
        text = p.read_text(encoding="utf-8", errors="replace")
        for name, rx in SECRET_PATTERNS.items():
            if rx.search(text):
                issues.append(Issue(p.relative_to(root).as_posix(), "private-data", f"possible {name} found; public repo must not contain it"))
    return issues


CATALOG = "knowledge/models/README.md"
CATALOG_ROW_RE = re.compile(r"^\| `(?P<id>[a-z0-9-]+)` \| (?P<title>[^|]+) \| (?P<kind>[^|]+) \| [^|]* \| (?P<status>[^|]+) \|")


def check_catalog(root: Path, notes: list[Note]) -> list[Issue]:
    """Catalog and notes must agree: every unit is listed; every non-candidate row links to the unit with that id."""
    path = root / CATALOG
    if not path.exists():
        return []
    issues, rows = [], {}
    for line in path.read_text(encoding="utf-8").split("\n"):
        m = CATALOG_ROW_RE.match(line)
        if not m:
            continue
        rid = m["id"]
        if rid in rows:
            issues.append(Issue(CATALOG, "catalog-duplicate", f"id '{rid}' listed twice"))
        rows[rid] = m
    by_id = {n.id: n for n in notes}
    for n in notes:
        if n.id not in rows:
            issues.append(Issue(n.rel, "catalog-missing", f"id '{n.id}' is not listed in {CATALOG}"))
    for rid, m in sorted(rows.items()):
        status = m["status"].strip()
        if status == "Candidate":
            if rid in by_id:
                issues.append(Issue(CATALOG, "catalog-status", f"'{rid}' has a note but is still marked Candidate"))
            continue
        links = local_links(m["title"])
        target = (path.parent / links[0]).resolve() if links else None
        note = by_id.get(rid)
        if note is None or target != note.path.resolve():
            issues.append(Issue(CATALOG, "catalog-link", f"'{rid}' is marked '{status}' but does not link to its note"))
    return issues


def run_all(root: Path) -> tuple[list[Issue], list[Note], list[dict]]:
    schema, vocab, sections_cfg = load_config(root)
    notes, issues = load_units(root)
    ids: dict[str, str] = {}
    for note in notes:
        for err in jsonschema_lite.validate(note.meta, schema):
            issues.append(Issue(note.rel, "schema", err))
        if note.id:
            if note.id in ids:
                issues.append(Issue(note.rel, "duplicate-id", f"id '{note.id}' also used by {ids[note.id]}"))
            ids.setdefault(note.id, note.rel)
        issues += check_note_structure(note, sections_cfg)
    conn_issues, edges = check_connections(notes, vocab, sections_cfg, root)
    issues += conn_issues
    for cyc in find_cycles(edges, vocab):
        issues.append(Issue("(graph)", "cycle", f"{cyc[0]} cycle: {' -> '.join(cyc[1:])}"))
    issues += check_catalog(root, notes)
    issues += check_links(root)
    issues += check_secrets(root)
    return sorted(set(issues)), notes, edges
