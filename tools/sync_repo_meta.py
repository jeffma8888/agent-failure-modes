#!/usr/bin/env python3
"""Keep the GitHub repository description in step with the corpus.

The description is the first thing a visitor (or an agent listing repositories)
reads, and it quotes counts. Hand-edited counts go stale the day the next incident
lands, so this computes the text from tools/corpus.py instead.

    python3 tools/sync_repo_meta.py                            # print it; no side effect
    python3 tools/sync_repo_meta.py --repo OWNER/NAME          # dry run: also name the target
    python3 tools/sync_repo_meta.py --apply --repo OWNER/NAME  # gh repo edit OWNER/NAME ...

--apply edits a public repository's metadata: a maintainer action, and the target is
always named. It is never inferred from the checkout's remote, because a scratch clone's
origin may be a local path or a fork.
"""
from __future__ import annotations
import argparse, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from corpus import INCIDENTS, CLASSES, PRACTICES, TOPICS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_LEN = 350  # GitHub caps the description at 350 characters


def counts(incidents=None, classes=None, topics=None, practices=None) -> dict[str, int]:
    """stubs: recurrence records (a repeat filed under its own id); entries: dated
    `recurrences` entries (a repeat recorded on its canonical, with no record of its own)."""
    incidents = INCIDENTS if incidents is None else incidents
    stubs = sum(1 for i in incidents if i.get("recurrence_of"))
    entries = sum(len(i.get("recurrences", [])) for i in incidents)
    return {"incidents": len(incidents),
            "classes": len(CLASSES if classes is None else classes),
            "topics": len(TOPICS if topics is None else topics),
            "practices": len(PRACTICES if practices is None else practices),
            "distinct": len(incidents) - stubs,
            "stubs": stubs,
            "entries": entries,
            "occurrences": len(incidents) + entries}


def description(c: dict[str, int] | None = None) -> str:
    """Every incident record is one occurrence, so a separate occurrence count is quoted only
    once dated entries make the two differ."""
    c = c or counts()
    split = f" ({c['distinct']} distinct failures; {c['stubs']} are repeats of an earlier one)" if c["stubs"] else ""
    occ = f", {c['occurrences']} occurrences in all," if c["occurrences"] != c["incidents"] else ""
    topics = f" and {c['topics']} topics" if c["topics"] else ""
    text = (f"Post-mortems from autonomous multi-agent build loops in production: {c['incidents']} real "
            f"incidents{split}{occ} across {c['classes']} failure classes{topics}, each with a signature, "
            "root cause, fix and a one-line rule an agent can apply. Agents: start at AGENTS.md.")
    if len(text) > MAX_LEN:
        text = (f"{c['incidents']} post-mortems of autonomous agent-loop failures across "
                f"{c['classes']} failure classes, each with a fix and a one-line rule. "
                "Agents: start at AGENTS.md.")
    assert len(text) <= MAX_LEN, len(text)
    return text


def repo_name(raw: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", raw):
        raise argparse.ArgumentTypeError(f"expected OWNER/NAME of a GitHub repository, got {raw!r}")
    return raw


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--repo", type=repo_name, metavar="OWNER/NAME",
                    help="the GitHub repository whose description --apply edits (required with --apply)")
    ap.add_argument("--apply", action="store_true",
                    help="run gh repo edit OWNER/NAME --description ... (an external, maintainer-only edit)")
    a = ap.parse_args(argv)
    if a.apply and not a.repo:
        ap.error("--apply needs --repo OWNER/NAME: name the public repository to edit")
    text = description()
    print(text)
    if not a.apply:
        if a.repo:
            print(f"dry run: --apply would run gh repo edit {a.repo} --description <the text above>",
                  file=sys.stderr)
        else:
            print("dry run: nothing edited; --apply --repo OWNER/NAME edits that repository",
                  file=sys.stderr)
        return 0
    subprocess.run(["gh", "repo", "edit", a.repo, "--description", text], cwd=ROOT, check=True)
    print(f"applied: gh repo edit {a.repo} --description", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
