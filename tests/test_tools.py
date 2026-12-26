"""Tests for tools/sophia. Run: python3 -m unittest discover -s tests -v"""
from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

from tools.sophia import build, checks, query
from tools.sophia.notes import FrontmatterError, parse_frontmatter

REPO = Path(__file__).resolve().parents[1]

SECTIONS = """
## Essence
{essence}

## How it works
A mechanism explained in enough words to pass the minimum length check.

## Case study (synthetic)
**Case type:** synthetic
An invented case, clearly labelled, long enough to pass the length check.

## Real-world examples
Engineering, finance and learning examples, long enough to pass the check.

## When to use it
{cue}

## Common mistakes
Confusing it with neighbouring ideas, described at sufficient length here.

## Try it now
One exercise with feedback, described with enough words to pass the check.

## Limits and counterexamples
Where it fails, written with enough characters to satisfy the validator.

## Evidence and uncertainty
Conceptual model; no measured outcome. Long enough to pass the check.

## Connections
{connections}

## Sources
- [Example source](https://example.org/source) — supports the definition.
"""


def note_text(nid: str, title: str, connections: str, cue: str = "When the situation has repeated retries and duplicate effects.", extra_meta: str = "") -> str:
    return (
        f"---\nid: {nid}\ntitle: {title}\nkind: mental-model\ndomains: [testing]\naliases: []\nlevel: foundation\n"
        f"status: draft\nreviewed: 2026-12-26\nschema_version: 2\nevidence: conceptual test fixture only\n"
        f"summary: A fixture note used to test the SOPHIA validator.\n{extra_meta}---\n\n# {title}\n"
        + SECTIONS.format(essence=f"{title} essence text that is long enough for the check.", cue=cue, connections=connections)
    )


def conn(pred: str, target: str, label: str = "Target") -> str:
    return f"- **{pred}** [{label}]({target}.md) — a rationale that is long enough to pass."


class Repo:
    """A throwaway repository with the real schemas and three valid notes a, b, c."""

    def __init__(self):
        self.root = Path(tempfile.mkdtemp())
        shutil.copytree(REPO / "schemas", self.root / "schemas")
        (self.root / "knowledge" / "x").mkdir(parents=True)
        self.write("a", "Alpha", "\n".join([conn("complements", "b"), conn("contrasts", "c"), conn("requires", "b")]))
        self.write("b", "Beta", "\n".join([conn("complements", "a"), conn("contrasts", "c"), conn("applies-in", "c")]))
        self.write("c", "Gamma", "\n".join([conn("complements", "a"), conn("contrasts", "b"), conn("limits", "a")]), cue="When a queue grows without bound under load.")

    def write(self, name: str, title: str, connections: str, **kw) -> Path:
        p = self.root / "knowledge" / "x" / f"{name}.md"
        p.write_text(note_text(name, title, connections, **kw), encoding="utf-8")
        return p

    def issues(self):
        issues, notes, edges = checks.run_all(self.root)
        return issues, notes, edges

    def codes(self):
        return sorted({i.code for i in self.issues()[0]})

    def close(self):
        shutil.rmtree(self.root)


class FrontmatterTests(unittest.TestCase):
    def test_flat_scalars_and_lists(self):
        meta, body = parse_frontmatter("---\nid: x\ndomains: [a, \"b, c\"]\naliases:\n  - one\nschema_version: 2\n---\nbody")
        self.assertEqual(meta, {"id": "x", "domains": ["a", "b, c"], "aliases": ["one"], "schema_version": 2})
        self.assertEqual(body, "body")

    def test_apostrophe_inside_unquoted_item(self):
        meta, _ = parse_frontmatter("---\naliases: [Bayes' rule, 'quoted, item']\n---\n")
        self.assertEqual(meta["aliases"], ["Bayes' rule", "quoted, item"])

    def test_nesting_rejected(self):
        with self.assertRaises(FrontmatterError):
            parse_frontmatter("---\nmeta:\n  key: value\n---\n")

    def test_duplicate_key_rejected(self):
        with self.assertRaises(FrontmatterError):
            parse_frontmatter("---\nid: a\nid: b\n---\n")


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.repo = Repo()

    def tearDown(self):
        self.repo.close()

    def test_valid_repo_has_no_issues(self):
        issues, notes, edges = self.repo.issues()
        self.assertEqual([str(i) for i in issues], [])
        self.assertEqual(len(notes), 3)
        self.assertEqual(len(edges), 9)

    def test_unknown_predicate(self):
        self.repo.write("a", "Alpha", "\n".join([conn("related-to", "b"), conn("complements", "b"), conn("contrasts", "c"), conn("limits", "c")]))
        self.assertIn("predicate", self.repo.codes())

    def test_missing_target_and_self_reference(self):
        self.repo.write("a", "Alpha", "\n".join([conn("complements", "nope"), conn("contrasts", "a"), conn("complements", "b"), conn("limits", "c")]))
        codes = self.repo.codes()
        self.assertIn("connection-target", codes)
        self.assertIn("self-reference", codes)

    def test_duplicate_relation_and_min_connections(self):
        self.repo.write("a", "Alpha", "\n".join([conn("complements", "b"), conn("complements", "b")]))
        codes = self.repo.codes()
        self.assertIn("duplicate-relation", codes)
        self.assertIn("connections-min", codes)

    def test_requires_cycle_detected(self):
        self.repo.write("b", "Beta", "\n".join([conn("requires", "a"), conn("contrasts", "c"), conn("applies-in", "c")]))
        self.assertIn("cycle", self.repo.codes())

    def test_duplicate_id(self):
        (self.repo.root / "knowledge" / "x" / "a2.md").write_text(note_text("a", "Alpha two", "\n".join([conn("complements", "b"), conn("contrasts", "c"), conn("limits", "c")])), encoding="utf-8")
        self.assertIn("duplicate-id", self.repo.codes())

    def test_schema_rejects_bad_enum_and_extra_field(self):
        p = self.repo.write("a", "Alpha", "\n".join([conn("complements", "b"), conn("contrasts", "c"), conn("limits", "c")]), extra_meta="colour: blue\n")
        p.write_text(p.read_text().replace("level: foundation", "level: expert"), encoding="utf-8")
        msgs = [i.message for i in self.repo.issues()[0] if i.code == "schema"]
        self.assertTrue(any("expert" in m for m in msgs))
        self.assertTrue(any("colour" in m for m in msgs))

    def test_missing_section_and_case_type(self):
        p = self.repo.root / "knowledge" / "x" / "a.md"
        text = p.read_text().replace("## Try it now", "## Practice").replace("**Case type:** synthetic", "An unlabeled case.")
        p.write_text(text, encoding="utf-8")
        codes = self.repo.codes()
        self.assertIn("section-missing", codes)
        self.assertIn("case-type", codes)

    def test_documented_case_needs_link(self):
        p = self.repo.root / "knowledge" / "x" / "a.md"
        p.write_text(p.read_text().replace("**Case type:** synthetic", "**Case type:** documented"), encoding="utf-8")
        self.assertIn("case-source", self.repo.codes())

    def test_broken_link_and_secret(self):
        email = "someone" + "@" + "example.com"  # built at runtime so the repo scan does not flag this file
        (self.repo.root / "README.md").write_text(f"[gone](docs/missing.md) contact {email}\n", encoding="utf-8")
        codes = self.repo.codes()
        self.assertIn("broken-link", codes)
        self.assertIn("private-data", codes)

    def test_catalog_must_match_notes(self):
        models = self.repo.root / "knowledge" / "models"
        models.mkdir()
        rows = ["| `a` | [Alpha](../x/a.md) | mental-model | cue | Draft v2 | R |", "| `b` | Beta | mental-model | cue | Candidate | R |"]
        (models / "README.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
        codes = self.repo.codes()
        self.assertIn("catalog-status", codes)   # b has a note but is Candidate
        self.assertIn("catalog-missing", codes)  # c is not listed
        self.assertNotIn("catalog-link", codes)

    def test_build_is_deterministic(self):
        _, notes, edges = self.repo.issues()
        first = build.render(notes, edges)
        _, notes2, edges2 = self.repo.issues()
        self.assertEqual(first, build.render(notes2, edges2))
        build.write(self.repo.root, first)
        self.assertEqual(build.stale(self.repo.root, first), [])

    def test_query_ranks_matching_cue(self):
        _, notes, _ = self.repo.issues()
        hits = query.search(notes, "my queue grows under load", 1)
        self.assertEqual(hits[0][1].id, "c")


class RealRepoTests(unittest.TestCase):
    """The canonical repository itself must validate and its generated files must be current."""

    def test_repository_validates(self):
        issues, _, _ = checks.run_all(REPO)
        self.assertEqual([str(i) for i in issues], [])

    def test_generated_artifacts_current(self):
        _, notes, edges = checks.run_all(REPO)
        self.assertEqual(build.stale(REPO, build.render(notes, edges)), [])


if __name__ == "__main__":
    unittest.main()
