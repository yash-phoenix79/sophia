"""SOPHIA repository tool.

  python3 -m tools.sophia validate          integrity checks (exit 1 on any issue)
  python3 -m tools.sophia build [--check]   regenerate generated/*; --check fails if stale
  python3 -m tools.sophia query "text" [-k 3] [--json]
  python3 -m tools.sophia show ID [--sections essence,limits and counterexamples]
  python3 -m tools.sophia bench             retrieval benchmark (evals/retrieval-benchmark.json)
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import build, checks, query

ROOT = Path(__file__).resolve().parents[2]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="sophia", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, default=ROOT)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate")
    b = sub.add_parser("build")
    b.add_argument("--check", action="store_true")
    q = sub.add_parser("query")
    q.add_argument("text")
    q.add_argument("-k", type=int, default=3)
    q.add_argument("--json", action="store_true")
    s = sub.add_parser("show")
    s.add_argument("id")
    s.add_argument("--sections", default="essence,when to use it,limits and counterexamples")
    bench = sub.add_parser("bench")
    bench.add_argument("--min-top3", type=float, default=None, help="fail if top-3 hit rate is below this")
    args = ap.parse_args(argv)
    root = args.root.resolve()

    issues, notes, edges = checks.run_all(root)

    if args.cmd == "validate":
        for i in issues:
            print(i)
        print(f"{len(notes)} unit(s), {len(edges)} typed edge(s), {len(issues)} issue(s)")
        return 1 if issues else 0

    if args.cmd == "build":
        outputs = build.render(notes, edges)
        if args.check:
            stale = build.stale(root, outputs)
            for rel in stale:
                print(f"stale: {rel} (run: python3 -m tools.sophia build)")
            return 1 if stale else 0
        changed = build.write(root, outputs)
        print("updated: " + (", ".join(changed) if changed else "nothing (already current)"))
        return 0

    if args.cmd == "query":
        hits = query.search(notes, args.text, args.k)
        if args.json:
            print(json.dumps([dict(score=s, **query.record(n, edges)) for s, n in hits], indent=2, ensure_ascii=False))
        else:
            for s, n in hits:
                print(f"{s:7.2f}  {n.id}  ({n.rel})\n         {n.meta.get('summary', '')}")
            if not hits:
                print("no match; SOPHIA may not cover this question")
        return 0

    if args.cmd == "show":
        match = [n for n in notes if n.id == args.id]
        if not match:
            print(f"unknown id: {args.id}", file=sys.stderr)
            return 2
        secs = [x.strip() for x in args.sections.split(",") if x.strip()]
        print(json.dumps(query.record(match[0], edges, secs), indent=2, ensure_ascii=False))
        return 0

    if args.cmd == "bench":
        cases = json.loads((root / "evals" / "retrieval-benchmark.json").read_text(encoding="utf-8"))["cases"]
        hit1 = hit3 = 0
        for c in cases:
            ids = [n.id for _, n in query.search(notes, c["question"], 3)]
            ok1, ok3 = bool(ids) and ids[0] in c["expected"], bool(set(ids) & set(c["expected"]))
            hit1 += ok1
            hit3 += ok3
            print(f"{'PASS' if ok3 else 'MISS'}  top1={'y' if ok1 else 'n'}  expected={c['expected']}  got={ids}  q={c['question'][:70]}")
        n = len(cases)
        print(f"top-1 {hit1}/{n} = {hit1 / n:.2f}; top-3 {hit3}/{n} = {hit3 / n:.2f}")
        if args.min_top3 is not None and hit3 / n < args.min_top3:
            return 1
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
