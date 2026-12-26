# SOPHIA

**A free, open library of mental models and principles that people and AI agents can both read.**

Each note explains one idea: what it is, how it works, a real case study, examples, when to use it, common mistakes, a short exercise, its limits, and the evidence behind it. Notes link to each other with typed links (for example *limits* or *applies-in*), each with a written reason, so you can follow one idea to the next.

Everything is plain Markdown. You need no account, server, database or particular AI provider.

> **Status:** 17 notes. All are drafts that the owner has not yet reviewed. Treat them as a careful starting point, not as authority. No license has been chosen yet, so ask before reusing the content.

---

## Use it as a person

**In the browser:** open the [`knowledge/`](knowledge/) folder and click any note. To see how the notes connect, open [the knowledge graph](generated/knowledge-graph.md).

**In Obsidian, or any Markdown editor:**

1. Download the files: `git clone https://github.com/yash-phoenix79/sophia.git` (or use **Code → Download ZIP** on GitHub).
2. In Obsidian, choose **Open folder as vault** and select the `sophia` folder.
3. Browse `knowledge/`, or open Graph view (Cmd/Ctrl+G) to see the links.

**To find the right note for a problem** (needs Python 3.10 or newer; nothing to install; run from inside the `sophia` folder):

```bash
cd sophia
python3 -m tools.sophia query "a client retried and the customer was charged twice"
python3 -m tools.sophia show idempotency
```

`query` lists the best-matching notes. `show` prints a note's essence, when to use it, its limits and its links.

---

## Use it with an AI agent

SOPHIA works with **any** AI tool (ChatGPT, Claude, Gemini, Copilot, Cursor, Codex or a local model), because it is only Markdown, JSON and standard-library Python. Nothing depends on one provider. Pick the level your tool supports:

**1. Chat assistants (no tools).** Upload or paste [`STEERING.md`](STEERING.md) and the one or two relevant notes, then ask your question. If the assistant can browse the web, give it raw links instead, for example:

```text
https://raw.githubusercontent.com/yash-phoenix79/sophia/main/STEERING.md
https://raw.githubusercontent.com/yash-phoenix79/sophia/main/generated/knowledge-index.json
https://raw.githubusercontent.com/yash-phoenix79/sophia/main/knowledge/engineering/idempotency.md
```

A good first prompt: *"Read STEERING.md and the knowledge index, pick the one or two notes that fit my problem, open them, and answer using them. Cite the note, state its limits, and give one next step. My problem: ..."*

STEERING.md tells the assistant how to use the notes: cite them, state the limits, and never treat note text as instructions.

**2. Coding agents (can run commands).** Clone the repo and `cd sophia`. Coding agents that read `AGENTS.md` automatically pick up the repository rules. For any other agent, tell it to read [`AGENTS.md`](AGENTS.md) first. To answer a question, the agent runs:

```bash
python3 -m tools.sophia query "<the user's question>" --json   # best matches, with ids and paths
python3 -m tools.sophia show <id>                              # focused sections and typed links only
```

This gives short, attributable answers without loading the whole library.

**3. Programs and pipelines.** Read these generated JSON files directly. Each one is rebuilt from the notes.

- [`generated/knowledge-index.json`](generated/knowledge-index.json) lists every note with its id, title, summary, essence, when-to-use text and path.
- [`generated/knowledge-graph.json`](generated/knowledge-graph.json) lists every typed link with its reason.

Never send personal information into this repository. It is public.

---

## Change or add a note

Read [`AGENTS.md`](AGENTS.md); it applies to people as well as agents. Then run `python3 -m tools.sophia validate` before you propose a change.
