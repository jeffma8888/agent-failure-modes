#!/usr/bin/env python3
"""Banned-token scanner: keeps private material out of a public repository.

Two tiers, deliberately:

  PUBLIC_RULES   structural patterns that are safe to publish and useful to
                 anyone - absolute home paths, bare emails, IP addresses,
                 credential-shaped strings.

  private rules  literal names (an employer, a person, an internal system)
                 loaded from a gitignored JSON file if present. Literals ARE
                 the sensitive thing, so shipping them in the scanner would
                 leak precisely what the scanner exists to prevent. This is
                 not paranoia - it is the failure this repo documents twice:
                 a gate cannot see inside its own exemption (INC-0019), and a
                 clean commit identity says nothing about clean file CONTENT
                 (INC-0015). An earlier version of this file carried the
                 author's real name in a self-test sample and reported the
                 tree clean, because it skips itself.

Every rule must ship a self-test sample. `selftest()` is two-sided: each rule
must fire on its planted known-bad sample, and a known-good paragraph must not
trip any rule. A detector never proven against a known-bad sample is worthless,
and fail-open monitoring is worse than none (INC-0018).

It also fails CLOSED on a scan that cannot have proven anything. An earlier
version read sys.argv[1] blindly: `leakscan.py --repo .` walked a directory
named "--repo" that did not exist, loaded zero private rules, read zero files
and printed "clean". So an unknown flag, a root that is not a directory, and a
scan that read zero files all exit 2, and the summary line always states how
many files were read and how many rules ran.

Scope: inside a git work tree it scans what git would publish - tracked files
plus untracked files that are not ignored (`git ls-files --cached --others
--exclude-standard`). Walking the working directory also reports gitignored
local files that never ship, and a scan that is red on noise teaches people to
ignore red (INC-0479). `--worktree` keeps the full walk; outside git the walk
is the only option and is used automatically.

Usage:
    python3 tools/leakscan.py [root] [--worktree]
    root defaults to the repository that contains this file.
    exit 0 = clean, 1 = leaks found,
    2 = do not trust the output (bad usage, root not a directory, git listing
        failed, self-test failed, or zero files scanned)
"""
from __future__ import annotations
import argparse, json, os, re, subprocess, sys

PRIVATE_FILE = ".leakscan-private"

# (name, regex, why, self-test sample). Matched case-insensitively.
PUBLIC_RULES: list[tuple[str, str, str, str]] = [
    ("home-path", r"/(?:Users|home)/[a-z][a-z0-9._-]*",
     "machine-local absolute path exposes an account name",
     "the log was at /Users/someone/projects/x"),
    ("bare-email", r"[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}",
     "email address in tracked content",
     "reach me at someone@example.com"),
    ("private-ip", r"\b(?:10|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b",
     "internal network address",
     "the host was 10.0.1.42 last week"),
    ("aws-key", r"\bAKIA[0-9A-Z]{16}\b",
     "cloud access key id",
     "key AKIAIOSFODNN7EXAMPLE appeared"),
    ("bearer-token", r"\b(?:bearer|api[_-]?key|secret)\s*[:=]\s*\S{12,}",
     "credential-shaped assignment",
     "api_key = sk-abcdefghijklmnop"),
    ("private-key", r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
     "embedded private key",
     "-----BEGIN PRIVATE KEY-----"),
]

SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", ".venv", "node_modules", ".ruff_cache"}
SKIP_EXT = (".png", ".jpg", ".jpeg", ".pdf", ".bundle", ".ico", ".woff", ".woff2")
SELF = os.path.basename(__file__)

KNOWN_GOOD = (
    "The orchestrator was making progress while the reviewer kept taking the same path. "
    "A step baking for 600s is chronically over budget. Akin to a deadlock, but not one."
)


def load_private_rules(root: str) -> list[tuple[str, str, str, str]]:
    """Load literal rules from a gitignored JSON file, if the operator has one.

    Format: [{"name": "...", "pattern": "...", "why": "...", "sample": "..."}]
    Absent file is normal and not an error - a contributor has no private list.
    """
    path = os.path.join(root, PRIVATE_FILE)
    if not os.path.exists(path):
        return []
    try:
        raw = json.load(open(path, encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"WARNING: {PRIVATE_FILE} present but unreadable ({exc}); "
              f"structural rules only", file=sys.stderr)
        return []
    out = []
    for r in raw:
        try:
            out.append((r["name"], r["pattern"], r.get("why", ""), r["sample"]))
        except KeyError as exc:
            print(f"WARNING: {PRIVATE_FILE} entry missing {exc}; skipped", file=sys.stderr)
    return out


def rules_for(root: str) -> list[tuple[str, str, str, str]]:
    return PUBLIC_RULES + load_private_rules(root)


def scan_text(text: str, rules: list | None = None) -> list[tuple[str, str]]:
    hits = []
    for name, pat, _why, _sample in (rules if rules is not None else PUBLIC_RULES):
        for m in re.finditer(pat, text, re.IGNORECASE):
            hits.append((name, m.group(0)))
    return hits


def _skipped(relpath: str) -> bool:
    parts = relpath.replace(os.sep, "/").split("/")
    fn = parts[-1]
    # This file holds the patterns; the private list holds the literals.
    # A ".git" FILE is a worktree/submodule pointer (holds a local path); git never tracks it.
    return (any(p in SKIP_DIRS for p in parts[:-1])
            or fn in (SELF, PRIVATE_FILE, ".git") or fn.endswith(SKIP_EXT))


def git_publish_list(root: str) -> list[str] | None:
    """Paths under root, relative to it, that git would publish.

    Tracked plus untracked-not-ignored: what `git add -A && git push` would ship.
    None means root is not inside a git work tree (or git is not installed), so
    the caller walks instead. A git that says "work tree" and then fails to list
    raises: silently falling back would hide the failure.
    """
    try:
        probe = subprocess.run(["git", "-C", root, "rev-parse", "--is-inside-work-tree"],
                               capture_output=True, text=True)
    except OSError:
        return None
    if probe.returncode != 0 or probe.stdout.strip() != "true":
        return None
    ls = subprocess.run(["git", "-C", root, "ls-files", "-z", "--cached", "--others",
                         "--exclude-standard"], capture_output=True)
    if ls.returncode != 0:
        raise RuntimeError(f"git ls-files failed under {root}: "
                           f"{ls.stderr.decode(errors='replace').strip()}")
    # --cached lists a path once per stage during a merge conflict; dedupe, keep order.
    return list(dict.fromkeys(p for p in ls.stdout.decode("utf-8", "surrogateescape")
                              .split("\0") if p))


def walk_list(root: str) -> list[str]:
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        out.extend(os.path.relpath(os.path.join(dirpath, fn), root) for fn in filenames)
    return out


def scan_files(root: str, relpaths: list[str], rules: list
               ) -> tuple[dict[str, list[tuple[str, str]]], int]:
    """Scan the listed files. Returns (hits per file, number of files actually read)."""
    found: dict[str, list[tuple[str, str]]] = {}
    scanned = 0
    for rel in relpaths:
        if _skipped(rel):
            continue
        fp = os.path.join(root, rel)
        if not os.path.isfile(fp):
            continue  # deleted-but-tracked, or a submodule gitlink
        try:
            with open(fp, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
        except OSError:
            continue
        scanned += 1
        if hits := scan_text(text, rules):
            found[rel] = hits
    return found, scanned


def scan_tree(root: str, rules: list | None = None, worktree: bool = False
              ) -> tuple[dict[str, list[tuple[str, str]]], int, str]:
    """Returns (hits per file, files read, description of what was scanned)."""
    rules = rules if rules is not None else rules_for(root)
    listed = None if worktree else git_publish_list(root)
    if listed is None:
        mode = "walk of every file, --worktree" if worktree else \
            "walk of every file, not a git work tree"
        listed = walk_list(root)
    else:
        mode = "what git would publish: tracked + untracked-not-ignored"
    found, scanned = scan_files(root, listed, rules)
    return found, scanned, mode


def selftest(rules: list | None = None) -> list[str]:
    """Two-sided. Every rule fires on its planted sample; clean text stays clean."""
    rules = rules if rules is not None else PUBLIC_RULES
    failures = []
    for name, pat, _why, sample in rules:
        if not any(h[0] == name for h in scan_text(sample, rules)):
            failures.append(f"{name}: FAILED to fire on its own known-bad sample")
    if bad := scan_text(KNOWN_GOOD, rules):
        failures.append(f"false positive on known-good text: {bad}")
    return failures


def default_root() -> str:
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(
        prog="leakscan.py",
        description="Banned-token scan of what this repository would publish. "
                    "Exit 0 clean, 1 leaks, 2 output not trustworthy.")
    ap.add_argument("root", nargs="?", default=default_root(),
                    help="directory to scan (default: the repository containing this script)")
    ap.add_argument("--worktree", action="store_true",
                    help="walk every file under root, including gitignored ones, "
                         "instead of the files git would publish")
    return ap.parse_args(argv)  # unknown flag or extra argument: argparse exits 2


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    root = args.root
    if not os.path.isdir(root):
        what = "does not exist" if not os.path.exists(root) else "is not a directory"
        print(f"ERROR: scan root {root!r} {what} - nothing would be scanned, "
              f"refusing to report clean", file=sys.stderr)
        return 2
    rules = rules_for(root)
    n_priv = len(rules) - len(PUBLIC_RULES)
    counts = f"{len(PUBLIC_RULES)} public + {n_priv} private rules"

    if fails := selftest(rules):
        print("SELF-TEST FAILED - scanner is not trustworthy, output means nothing:")
        for f in fails:
            print("  ", f)
        return 2
    print(f"self-test OK ({counts} fire on planted samples, no false positive)")
    if not n_priv:
        print(f"note: no {PRIVATE_FILE} found - structural rules only. "
              f"See {PRIVATE_FILE}.example to add literal names before publishing.")

    try:
        found, scanned, mode = scan_tree(root, rules, worktree=args.worktree)
    except RuntimeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    where = f"{scanned} file(s) scanned under {root} ({mode}; {counts})"
    if scanned == 0:
        hint = "; if everything here is gitignored, --worktree walks it" \
            if mode.startswith("what git") else ""
        print(f"SCANNED NOTHING: {where} - a scan that read nothing proves nothing, "
              f"not reporting clean{hint}")
        return 2
    if not found:
        print(f"clean: no banned tokens in {where}")
        return 0
    print(f"LEAKS FOUND in {len(found)} of {where}")
    for fp, hits in sorted(found.items()):
        uniq = sorted({f"{n}:{v}" for n, v in hits})
        print(f"  {fp}: {', '.join(uniq[:8])}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
