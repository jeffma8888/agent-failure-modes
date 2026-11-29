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
                 tree clean, because it skipped itself.

So nothing is skipped by name any more. This file is scanned like any other:
private rules apply to it in full, and public rules pass over ONLY the exact
text of the planted samples in PUBLIC_RULES, and only at SELF_PATH.

Every rule must ship a self-test sample. `selftest()` is two-sided: each rule
must fire on its planted known-bad sample, and a known-good paragraph must not
trip any rule. A detector never proven against a known-bad sample is worthless,
and fail-open monitoring is worse than none (INC-0018).

It fails CLOSED (exit 2) on a scan that cannot have proven anything: an unknown
flag, a root that is not a directory, a git probe that fails for any reason but
"not a repository", a listed file that cannot be read, a present private list
that is unreadable, malformed or empty, a failed self-test, zero files read.

Scope inside a git work tree: the publish set as it stands NOW - every index
entry (its staged blob) and its working-tree version, plus every untracked file
that is not ignored; that is what `git commit` or `git add -A && git commit`
would ship. Every listed path is scanned whatever its directory, extension or
name, and the path name itself is scanned too. A symlink is scanned as git
stores it, as its target string; it is never followed. Submodule contents are
not scanned (they are counted). HISTORY IS NOT SCANNED: a leak committed and
then redacted still ships in the earlier commit. A root below the repository
top scans that subtree; the private list always comes from the repository top.
Gitignored files never ship, and a scan red on that noise teaches people to
ignore red (INC-0479). `--worktree`, or a root outside git, walks every file
under root instead, skipping only WALK_SKIP_DIRS and `.git` pointer files.

Binary policy: UTF-8 without NUL bytes, or BOM-marked UTF-8/16/32, is text.
Anything else is binary: its raw bytes are scanned as UTF-8-with-replacement, Latin-1
and UTF-16 LE/BE, which catches ASCII and UTF-16 tokens but not compressed or
encoded content (PDF streams, images, archives). Binaries are counted in the
summary line, never silently passed as text.

Usage:
    python3 tools/leakscan.py [root] [--worktree]
    root defaults to the repository that contains this file.
    exit 0 = clean, 1 = leaks found, 2 = do not trust the output
"""
from __future__ import annotations
import argparse, codecs, json, os, re, stat, subprocess, sys

PRIVATE_FILE = ".leakscan-private"
SELF_PATH = "tools/leakscan.py"  # relative to the repository top (walk: to the root)
WALK_SKIP_DIRS = (".git", "__pycache__", ".pytest_cache", ".venv", "node_modules", ".ruff_cache")
LINK_MODES = {"120000"}
FILE_MODES = {"100644", "100755"}
GITLINK = "160000"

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

KNOWN_GOOD = (
    "The orchestrator was making progress while the reviewer kept taking the same path. "
    "A step baking for 600s is chronically over budget. Akin to a deadlock, but not one."
)


class ScanError(Exception):
    """The scan cannot be trusted: exit 2, never a verdict."""


def shown(s: str) -> str:
    """One finding per line: escape a path or value that could split or blur a record."""
    return s if s.isprintable() and s == s.strip() and not set(s) & set("\"\\") \
        else json.dumps(s)


SELF_SAMPLES = tuple(r[3] for r in PUBLIC_RULES)  # blanked for public rules at SELF_PATH only
PUBLIC_NAMES = frozenset(r[0] for r in PUBLIC_RULES)


def load_private_rules(rule_root: str) -> list[tuple[str, str, str, str]]:
    """Literal rules from `rule_root/.leakscan-private`, if the operator has one.

    Format: [{"name": "...", "pattern": "...", "why": "...", "sample": "..."}]
    Absent is normal - a contributor has no private list - and yields []. A list
    that is present but unreadable, malformed, empty, or has any bad entry raises
    ScanError: a broken private gate must never pass as a structural-only clean.
    Messages never echo a pattern or sample.
    """
    path = os.path.join(rule_root, PRIVATE_FILE)
    if not os.path.lexists(path):
        return []
    try:
        with open(path, encoding="utf-8") as fh:
            raw = json.load(fh)
    except (OSError, ValueError) as exc:  # JSONDecodeError and UnicodeDecodeError are ValueErrors
        raise ScanError(f"{path} is present but unreadable or not JSON "
                        f"({type(exc).__name__}: {exc})") from None
    if not isinstance(raw, list) or not raw:
        raise ScanError(f"{path} must be a non-empty JSON list of rules; a present "
                        f"private list that yields zero rules is not a private gate")
    out, names = [], set(PUBLIC_NAMES)
    for i, r in enumerate(raw):
        where = f"{path} entry {i}"
        if not isinstance(r, dict):
            raise ScanError(f"{where} is not a JSON object")
        for key in ("name", "pattern", "sample"):
            if not isinstance(r.get(key), str) or not r[key].strip():
                raise ScanError(f"{where} lacks a non-empty string {key!r}")
        if not isinstance(r.get("why", ""), str):
            raise ScanError(f"{where} has a non-string 'why'")
        if r["name"] in names:
            raise ScanError(f"{where} repeats rule name {r['name']!r}")
        names.add(r["name"])
        try:
            re.compile(r["pattern"], re.IGNORECASE)
        except re.error as exc:
            raise ScanError(f"{where} ({r['name']!r}): pattern does not compile ({exc})") from None
        out.append((r["name"], r["pattern"], r.get("why", ""), r["sample"]))
    return out


def scan_text(text: str, rules: list | None = None) -> list[tuple[str, str]]:
    hits = []
    for name, pat, _why, _sample in (rules if rules is not None else PUBLIC_RULES):
        for m in re.finditer(pat, text, re.IGNORECASE):
            hits.append((name, m.group(0)))
    return hits


def text_views(data: bytes) -> tuple[list[str], bool]:
    """(texts to scan, is_binary). See the binary policy in the module docstring."""
    for bom, enc in ((codecs.BOM_UTF32_LE, "utf-32"), (codecs.BOM_UTF32_BE, "utf-32"),
                     (codecs.BOM_UTF8, "utf-8-sig"), (codecs.BOM_UTF16_LE, "utf-16"),
                     (codecs.BOM_UTF16_BE, "utf-16")):
        if data.startswith(bom):
            try:
                return [data.decode(enc)], False
            except UnicodeDecodeError:
                break
    if b"\0" not in data:
        try:
            return [data.decode("utf-8")], False
        except UnicodeDecodeError:
            pass
    return [data.decode("utf-8", "replace"), data.decode("latin-1"),
            data.decode("utf-16-le", "ignore"), data.decode("utf-16-be", "ignore")], True


def dotgit_above(root: str) -> str | None:
    """The first .git entry at or above root, stopping where git discovery stops
    (GIT_CEILING_DIRECTORIES); None if there is none. Needs no git binary."""
    ceilings = {os.path.realpath(c) for c in
                os.environ.get("GIT_CEILING_DIRECTORIES", "").split(os.pathsep) if c}
    d = os.path.realpath(root)
    while True:
        if os.path.lexists(os.path.join(d, ".git")):
            return os.path.join(d, ".git")
        parent = os.path.dirname(d)
        if parent == d or parent in ceilings:
            return None
        d = parent


def git_top(root: str) -> tuple[str | None, str]:
    """(repository top, why) for root. top None means walk; why says which case.

    Only a confirmed "not a git repository" (or a root inside .git) is non-git.
    git missing is disclosed as such; any other probe failure raises ScanError.
    """
    try:
        p = subprocess.run(["git", "-C", root, "rev-parse", "--is-inside-work-tree"],
                           capture_output=True, text=True)
    except OSError as exc:
        if marker := dotgit_above(root):
            # A walk cannot read the index, so a staged leak would pass: refuse, never degrade.
            raise ScanError(f"git unavailable ({type(exc).__name__}) but {root!r} is inside a git "
                            f"work tree ({marker!r}): the index cannot be read, so a default scan "
                            f"would miss staged content - install git, or pass --worktree for a "
                            f"hygiene-only walk that is not a publication scan")
        return None, f"git unavailable ({type(exc).__name__}), not inside a git work tree"
    if p.returncode != 0:
        if "not a git repository" in p.stderr:
            return None, "not a git work tree"
        raise ScanError(f"git probe failed under {root!r}: {p.stderr.strip()} - refusing to "
                        f"guess the publish set; --worktree walks the directory instead")
    if p.stdout.strip() != "true":
        return None, "not inside a git work tree"
    t = subprocess.run(["git", "-C", root, "rev-parse", "--show-toplevel"],
                       capture_output=True, text=True)
    if t.returncode != 0 or not t.stdout.strip():
        raise ScanError(f"git rev-parse --show-toplevel failed under {root!r}: {t.stderr.strip()}")
    return t.stdout.strip(), "git"


def _git(cwd: str, *args: str, data: bytes | None = None) -> bytes:
    p = subprocess.run(["git", "-C", cwd, *args], input=data, capture_output=True)
    if p.returncode != 0:
        raise ScanError(f"git {' '.join(args[:2])} failed under {cwd!r}: "
                        f"{p.stderr.decode(errors='replace').strip()}")
    return p.stdout


def _paths(out: bytes) -> list[str]:
    return [p for p in out.decode("utf-8", "surrogateescape").split("\0") if p]


def read_blobs(top: str, oids: list[str]) -> dict[str, bytes]:
    """Blob bytes for each object id, via one `git cat-file --batch`."""
    want = list(dict.fromkeys(oids))
    if not want:
        return {}
    out = _git(top, "cat-file", "--batch", data="".join(o + "\n" for o in want).encode())
    blobs, pos = {}, 0
    for oid in want:
        nl = out.index(b"\n", pos)
        head = out[pos:nl].split()
        if len(head) != 3 or head[1] != b"blob":
            raise ScanError(f"index object {oid} is unreadable ({out[pos:nl].decode(errors='replace')})")
        size = int(head[2])
        blobs[oid] = out[nl + 1:nl + 1 + size]
        pos = nl + 1 + size + 1
    return blobs


def read_entry(base: str, rel: str) -> tuple[bytes, bool] | None:
    """(bytes as git would store them, is_symlink) for base/rel; None if absent.

    A symlink yields its target string and is never followed; neither is a path
    whose parent directory is a symlink (git sees that path as gone). OSError
    (unreadable, or not a regular file or link) propagates to the caller.
    """
    fp = os.path.join(base, rel)
    parent = os.path.dirname(rel)
    if parent and os.path.realpath(os.path.join(base, parent)) != \
            os.path.normpath(os.path.join(os.path.realpath(base), parent)):
        return None
    try:
        st = os.lstat(fp)
    except (FileNotFoundError, NotADirectoryError):
        return None
    if stat.S_ISLNK(st.st_mode):
        return os.fsencode(os.readlink(fp)), True
    if stat.S_ISDIR(st.st_mode):
        return None  # a tracked path replaced by a directory; its files are listed as untracked
    if not stat.S_ISREG(st.st_mode):
        raise OSError(f"not a regular file or symlink (mode {oct(st.st_mode)})")
    with open(fp, "rb") as fh:
        return fh.read(), False


class Scan:
    """Accumulates one scan: findings, files read, and what was NOT fully checked."""

    def __init__(self, rules: list):
        self.rules = rules
        self.private = [r for r in rules if r[0] not in PUBLIC_NAMES]
        self.found: dict[str, list[tuple[str, str]]] = {}
        self.errors: list[tuple[str, str]] = []
        self.scanned = self.binary = self.links = self.submodules = self.exempted = 0

    def hit(self, rel: str, hits: list[tuple[str, str]]) -> None:
        if hits:
            self.found.setdefault(rel, []).extend(hits)

    def path_name(self, rel: str) -> None:
        self.hit(rel, [(f"{n} (in path name)", v) for n, v in scan_text(rel, self.rules)])

    def content(self, rel: str, datas: list[bytes]) -> None:
        if os.path.basename(rel) == PRIVATE_FILE:  # it holds the literals: never echo them
            self.hit(rel, [("private-list", "a private rule file is publishable; "
                                            "untrack it and keep it gitignored")])
            return
        binary = False
        for data in dict.fromkeys(datas):
            views, is_bin = text_views(data)
            binary |= is_bin
            for text in views:
                if rel == SELF_PATH:  # public rules skip only the exact planted samples
                    public = text
                    for sample in SELF_SAMPLES:
                        self.exempted += public.count(sample)
                        public = public.replace(sample, " ")
                    self.hit(rel, scan_text(public, PUBLIC_RULES) + scan_text(text, self.private))
                else:
                    self.hit(rel, scan_text(text, self.rules))
        self.binary += binary


def scan_git(root: str, top: str, rules: list) -> Scan:
    s = Scan(rules)
    tracked: dict[str, list[tuple[str, str]]] = {}
    for rec in _git(root, "ls-files", "-z", "--stage", "--full-name").split(b"\0"):
        if not rec:
            continue
        meta, _, path = rec.partition(b"\t")
        mode, oid, _stage = meta.decode().split(" ")
        tracked.setdefault(path.decode("utf-8", "surrogateescape"), []).append((mode, oid))
    untracked = _paths(_git(root, "ls-files", "-z", "--others", "--exclude-standard", "--full-name"))
    blobs = read_blobs(top, [o for ents in tracked.values() for m, o in ents
                             if m in FILE_MODES | LINK_MODES])
    for rel, ents in tracked.items():
        s.path_name(rel)
        modes = {m for m, _o in ents}
        if GITLINK in modes:
            # Only the gitlink object (a commit id) is skipped. A regular file or symlink now
            # standing at that path is what `git add -A` would stage, so it is scanned.
            try:
                wt = read_entry(top, rel)
            except OSError as exc:
                s.errors.append((rel, f"working-tree replacement of a submodule unreadable "
                                      f"({exc.strerror or exc})"))
                continue
            if wt is None:  # a checked-out (or absent) submodule: contents not scanned
                s.submodules += 1
                continue
            s.content(rel, [wt[0]])
            s.scanned += 1
            s.links += wt[1]
            continue
        if not modes <= FILE_MODES | LINK_MODES:
            s.errors.append((rel, f"unsupported index mode {', '.join(sorted(modes))}"))
            continue
        datas, link = [blobs[o] for _m, o in ents], bool(modes & LINK_MODES)
        try:
            wt = read_entry(top, rel)
        except OSError as exc:
            s.errors.append((rel, f"working-tree copy unreadable ({exc.strerror or exc})"))
            wt = None
        if wt is not None:
            datas.append(wt[0])
            link |= wt[1]
        s.content(rel, datas)
        s.scanned += 1
        s.links += link
    for rel in untracked:
        s.path_name(rel.rstrip("/"))
        if rel.endswith("/"):  # an embedded repository: `git add` would record a gitlink
            s.submodules += 1
            continue
        try:
            wt = read_entry(top, rel)
        except OSError as exc:
            s.errors.append((rel, f"unreadable ({exc.strerror or exc})"))
            continue
        if wt is None:
            s.errors.append((rel, "listed by git but gone from the working tree"))
            continue
        s.content(rel, [wt[0]])
        s.scanned += 1
        s.links += wt[1]
    return s


def scan_walk(root: str, rules: list, rule_file: str | None) -> tuple[Scan, int]:
    """Every file under root, minus WALK_SKIP_DIRS, `.git` pointer files and the rule source."""
    s, skipped = Scan(rules), 0

    def onerror(exc: OSError) -> None:
        s.errors.append((os.path.relpath(exc.filename or root, root), f"cannot list ({exc.strerror})"))

    entries = []
    for dirpath, dirnames, filenames in os.walk(root, onerror=onerror):
        keep = []
        for d in dirnames:
            if os.path.islink(os.path.join(dirpath, d)):
                filenames.append(d)  # scanned as its target string, never descended
            elif d in WALK_SKIP_DIRS:
                skipped += 1
            else:
                keep.append(d)
        dirnames[:] = keep
        for fn in filenames:
            fp = os.path.join(dirpath, fn)
            if fn == ".git" or (rule_file and os.path.abspath(fp) == rule_file):
                skipped += 1
                continue
            entries.append(os.path.relpath(fp, root).replace(os.sep, "/"))
    for rel in entries:
        s.path_name(rel)
        try:
            got = read_entry(root, rel)
        except OSError as exc:
            s.errors.append((rel, f"unreadable ({exc.strerror or exc})"))
            continue
        if got is None:
            s.errors.append((rel, "listed but gone"))
            continue
        s.content(rel, [got[0]])
        s.scanned += 1
        s.links += got[1]
    return s, skipped


def rule_root_for(root: str) -> str:
    """The private list lives at the repository top, else at the scan root."""
    try:
        top, _why = git_top(root)
    except ScanError:
        top = None
    return top or root


def rules_for(root: str) -> list[tuple[str, str, str, str]]:
    return PUBLIC_RULES + load_private_rules(rule_root_for(root))


def selftest(rules: list | None = None) -> list[str]:
    """Two-sided. Every rule fires on its planted sample; clean text stays clean."""
    rules = rules if rules is not None else PUBLIC_RULES
    failures = []
    for name, pat, _why, sample in rules:
        if not any(h[0] == name for h in scan_text(sample, rules)):
            failures.append(f"{name}: FAILED to fire on its own known-bad sample")
    if bad := scan_text(KNOWN_GOOD, rules):
        failures.append(f"false positive on known-good text: {[h[0] for h in bad]}")
    return failures


def default_root() -> str:
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(
        prog="leakscan.py",
        description="Banned-token scan of what this repository would publish now "
                    "(index + working tree; history is not scanned). "
                    "Exit 0 clean, 1 leaks, 2 output not trustworthy.")
    ap.add_argument("root", nargs="?", default=default_root(),
                    help="directory to scan (default: the repository containing this script); "
                         "a subdirectory of a repository scans that subtree")
    ap.add_argument("--worktree", action="store_true",
                    help="walk every file under root, including gitignored ones, "
                         "instead of the files git would publish")
    return ap.parse_args(argv)  # unknown flag or extra argument: argparse exits 2


def run(root: str, worktree: bool) -> int:
    try:
        top, why = git_top(root)
    except ScanError:
        if not worktree:
            raise
        top, why = None, "git probe failed"  # --worktree needs git only to find the rule root
    rule_root = top or root
    private = load_private_rules(rule_root)
    rules = PUBLIC_RULES + private
    counts = f"{len(PUBLIC_RULES)} public + {len(private)} private rules"
    if fails := selftest(rules):
        print("SELF-TEST FAILED - scanner is not trustworthy, output means nothing:")
        for f in fails:
            print("  ", f)
        return 2
    print(f"self-test OK ({counts} fire on planted samples, no false positive)")
    if private:
        print(f"private rules: {len(private)} loaded from {os.path.join(rule_root, PRIVATE_FILE)}")
    else:
        print(f"note: no {PRIVATE_FILE} at {rule_root} - structural rules only; say so in "
              f"your verification. See {PRIVATE_FILE}.example to add literal names.")

    if top and not worktree:
        s = scan_git(root, top, rules)
        sub = os.path.relpath(os.path.realpath(root), os.path.realpath(top))
        where = "" if sub == "." else f"subtree {shown(sub)} of repository {shown(top)}, "
        mode = (f"git publish set: {where}index + working tree of tracked and "
                f"untracked-not-ignored files, history NOT scanned")
    else:
        rule_file = os.path.abspath(os.path.join(rule_root, PRIVATE_FILE)) if private else None
        s, skipped = scan_walk(root, rules, rule_file)
        mode = (f"walk of every file, {'--worktree' if worktree else why}; skipped "
                f"{skipped} entr{'y' if skipped == 1 else 'ies'} ({', '.join(WALK_SKIP_DIRS)} "
                f"dirs, .git pointer files, the loaded {PRIVATE_FILE})")
    detail = (f"{mode}; {s.binary} binary (raw bytes only), {s.links} symlink(s) as "
              f"target strings, {s.submodules} submodule(s) not scanned; {counts}")
    where = f"{s.scanned} file(s) and their path names scanned under {shown(root)} ({detail})"
    if s.exempted:
        print(f"note: {s.exempted} planted public-rule sample(s) in {SELF_PATH} blanked for "
              f"public rules only (exact sample text; private rules see it in full)")
    if s.found:
        print(f"LEAKS FOUND in {len(s.found)} of {where}")
        for fp, hits in sorted(s.found.items()):
            uniq = sorted({f"{n}:{shown(v)}" for n, v in hits})
            print(f"  {shown(fp)}: {', '.join(uniq[:8])}")
    if s.errors:
        print(f"UNREADABLE: {len(s.errors)} listed path(s) could not be checked - a partial "
              f"scan is not clean ({where})")
        for fp, msg in s.errors:
            print(f"  {shown(fp)}: {msg}")
        return 2
    if s.found:
        return 1
    if s.scanned == 0:
        hint = "; if everything here is gitignored, --worktree walks it" if top and not worktree else ""
        print(f"SCANNED NOTHING: {where} - a scan that read nothing proves nothing, "
              f"not reporting clean{hint}")
        return 2
    print(f"clean: no banned tokens in {where}")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    root = args.root
    if not os.path.isdir(root):
        what = "does not exist" if not os.path.exists(root) else "is not a directory"
        print(f"ERROR: scan root {root!r} {what} - nothing would be scanned, "
              f"refusing to report clean", file=sys.stderr)
        return 2
    try:
        return run(root, args.worktree)
    except ScanError as exc:
        print(f"ERROR: {exc} - not reporting clean", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
