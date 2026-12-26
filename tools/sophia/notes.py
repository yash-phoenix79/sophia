"""Parse canonical SOPHIA Markdown notes. Standard library only.

Frontmatter is deliberately restricted to flat YAML (scalars, inline lists,
block lists of scalars) because the note standard requires Obsidian-friendly
flat properties. Anything nested is rejected rather than guessed.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
KEY_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*):(?:\s+(.*))?$")
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
CONNECTION_RE = re.compile(
    r"^- \*\*(?P<predicate>[a-z-]+)\*\* \[(?P<label>[^\]]+)\]\((?P<target>[^)\s]+)\)\s+(?:—|--)\s+(?P<rationale>.+)$"
)
CASE_TYPE_RE = re.compile(r"^\*\*Case type:\*\*\s+(documented|synthetic|interpretation)\b")

# Directories under knowledge/ that hold catalog/standard material, not units.
NON_UNIT_DIRS = {"models"}


class FrontmatterError(ValueError):
    pass


def _split_inline_list(inner: str) -> list[str]:
    items, buf, quote = [], [], None
    for ch in inner:
        if quote:
            if ch == quote:
                quote = None
            else:
                buf.append(ch)
        elif ch in "\"'" and not "".join(buf).strip():
            quote = ch  # a quote only opens at the start of an item; "Bayes' rule" stays literal
        elif ch == ",":
            items.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    if quote:
        raise FrontmatterError("unterminated quote in inline list")
    tail = "".join(buf).strip()
    if tail or items:
        items.append(tail)
    return [i for i in items if i != ""]


def _scalar(raw: str):
    v = raw.strip()
    if v.startswith("[") and v.endswith("]"):
        return _split_inline_list(v[1:-1])
    if v.startswith("{"):
        raise FrontmatterError("nested mappings are not allowed in flat frontmatter")
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    return v


def parse_frontmatter(text: str) -> tuple[dict | None, str]:
    """Return (metadata or None, body). Raises FrontmatterError on bad YAML subset."""
    m = FRONTMATTER_RE.match(text)
    if not m:
        return None, text
    meta: dict = {}
    current_list_key = None
    for lineno, line in enumerate(m.group(1).split("\n"), start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t")):
            stripped = line.strip()
            if current_list_key and stripped.startswith("- "):
                meta[current_list_key].append(_scalar(stripped[2:]))
                continue
            raise FrontmatterError(f"line {lineno}: indentation/nesting is not allowed")
        km = KEY_RE.match(line)
        if not km:
            raise FrontmatterError(f"line {lineno}: expected 'key: value'")
        key, value = km.group(1), km.group(2)
        if key in meta:
            raise FrontmatterError(f"line {lineno}: duplicate key '{key}'")
        if value is None or value.strip() == "":
            meta[key] = []
            current_list_key = key
        else:
            meta[key] = _scalar(value)
            current_list_key = None
    return meta, text[m.end():]


def split_sections(body: str) -> list[tuple[str, str]]:
    """Return [(h2 heading, section text)] in order, ignoring headings inside code fences."""
    sections: list[tuple[str, list[str]]] = []
    in_fence = False
    for line in body.split("\n"):
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
        if not in_fence and line.startswith("## "):
            sections.append((line[3:].strip(), []))
        elif sections:
            sections[-1][1].append(line)
    return [(h, "\n".join(lines).strip()) for h, lines in sections]


def normalize_heading(heading: str) -> str:
    """'Case study (documented)' -> 'case study'."""
    return re.sub(r"\s*\(.*\)\s*$", "", heading).strip().lower()


def strip_code(text: str) -> str:
    """Remove fenced and inline code so links inside code are not checked."""
    out, in_fence = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(re.sub(r"`[^`]*`", "", line))
    return "\n".join(out)


def local_links(text: str) -> list[str]:
    links = []
    for target in LINK_RE.findall(strip_code(text)):
        if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
            continue
        links.append(unquote(target.split("#", 1)[0]))
    return [t for t in links if t]


@dataclass
class Connection:
    predicate: str
    label: str
    target: str  # relative link as written
    rationale: str
    line: str


@dataclass
class Note:
    path: Path  # absolute
    rel: str  # repo-relative POSIX path
    meta: dict
    body: str
    sections: list[tuple[str, str]] = field(default_factory=list)

    @property
    def id(self) -> str:
        return str(self.meta.get("id", ""))

    def section(self, name: str) -> str | None:
        for heading, text in self.sections:
            if normalize_heading(heading) == name:
                return text
        return None

    def connections(self) -> tuple[list[Connection], list[str]]:
        """Parsed typed connections and the bullet lines that failed to parse."""
        text = self.section("connections") or ""
        parsed, bad = [], []
        for line in text.split("\n"):
            s = line.strip()
            if not s.startswith("- "):
                continue
            m = CONNECTION_RE.match(s)
            if m:
                parsed.append(Connection(m["predicate"], m["label"], unquote(m["target"].split("#", 1)[0]), m["rationale"].strip(), s))
            else:
                bad.append(s)
        return parsed, bad


def unit_paths(root: Path) -> list[Path]:
    base = root / "knowledge"
    paths = []
    for p in sorted(base.rglob("*.md")):
        rel_parts = p.relative_to(base).parts
        if p.name == "README.md" or rel_parts[0] in NON_UNIT_DIRS:
            continue
        paths.append(p)
    return paths


def load_note(root: Path, path: Path) -> Note:
    text = path.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(text)
    note = Note(path=path, rel=path.relative_to(root).as_posix(), meta=meta or {}, body=body)
    note.sections = split_sections(body)
    return note
