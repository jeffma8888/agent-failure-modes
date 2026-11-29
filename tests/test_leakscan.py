"""leakscan.py fails closed: it must never report clean on a scan that proved nothing.

Each behaviour is tested two-sided - the bad input is refused AND the good input
still passes - because a guard proven only on one side is half a guard (INC-0018).
Leak samples are assembled at runtime so this file never trips the scanner itself.
"""
from __future__ import annotations
import os, subprocess, sys
from pathlib import Path

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "tools", "leakscan.py")
sys.path.insert(0, os.path.join(ROOT, "tools"))

import leakscan  # noqa: E402

LEAK = "key " + "".join(["AKIA", "IOSFODNN7", "EXAMPLE"]) + " appeared\n"
CLEAN = "ordinary prose about a loop that kept making progress\n"


def run(*args: str, cwd: str | None = None, ceiling: str | None = None,
        script: str = SCRIPT, **env_extra: str):
    env = dict(os.environ)
    if ceiling:  # stop git discovering a repository above the test directory
        env["GIT_CEILING_DIRECTORIES"] = ceiling
    env.update(env_extra)
    return subprocess.run([sys.executable, script, *args], capture_output=True,
                          text=True, cwd=cwd, env=env)


def said_clean(stdout: str) -> bool:
    return any(line.startswith("clean") for line in stdout.splitlines())


def write(path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


@pytest.fixture
def base(tmp_path):
    """Symlink-free test root; also the git ceiling, so no outer repository is found."""
    return os.path.realpath(tmp_path)


def git(cwd: str, *args: str) -> None:
    subprocess.run(["git", "-C", cwd, *args], check=True, capture_output=True)


# (a) argparse: unknown flags exit 2; the positional root still works.

def test_unknown_flag_exits_2_and_never_says_clean(base):
    real = ceiling = base
    d = os.path.join(real, "plain")
    write(Path(d, "a.md"), CLEAN)
    r = run("--repo", d, ceiling=ceiling)
    assert r.returncode == 2, r.stdout + r.stderr
    assert "unrecognized arguments: --repo" in r.stderr
    assert not said_clean(r.stdout)


def test_positional_root_is_scanned(base):
    real = ceiling = base
    d = os.path.join(real, "plain")
    write(Path(d, "a.md"), CLEAN)
    r = run(d, ceiling=ceiling)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "clean: no banned tokens in 1 file(s) and their path names scanned" in r.stdout


def test_extra_positional_exits_2(base):
    real = ceiling = base
    r = run(real, real, ceiling=ceiling)
    assert r.returncode == 2


def test_default_root_is_the_repository():
    assert os.path.samefile(leakscan.parse_args([]).root, ROOT)
    assert leakscan.parse_args(["x"]).root == "x"
    assert leakscan.parse_args([]).worktree is False
    assert leakscan.parse_args(["--worktree"]).worktree is True
    with pytest.raises(SystemExit) as exc:
        leakscan.parse_args(["--repo", "."])
    assert exc.value.code == 2


# (b) a root that is missing or not a directory exits 2; a real directory does not.

def test_missing_root_exits_2(base):
    real = ceiling = base
    r = run(os.path.join(real, "does-not-exist"), ceiling=ceiling)
    assert r.returncode == 2
    assert "does not exist" in r.stderr
    assert not said_clean(r.stdout)


def test_file_as_root_exits_2(base):
    real = ceiling = base
    f = Path(real, "a.md")
    write(f, CLEAN)
    r = run(str(f), ceiling=ceiling)
    assert r.returncode == 2
    assert "is not a directory" in r.stderr


def test_existing_directory_root_is_accepted(base):
    real = ceiling = base
    write(Path(real, "a.md"), CLEAN)
    assert run(real, ceiling=ceiling).returncode == 0


# (c) zero files read exits 2; the summary always states files scanned and rule counts.

def test_empty_directory_scanned_nothing_exits_2(base):
    real = ceiling = base
    r = run(real, ceiling=ceiling)
    assert r.returncode == 2, r.stdout + r.stderr
    assert "SCANNED NOTHING: 0 file(s)" in r.stdout
    assert "6 public + 0 private rules" in r.stdout
    assert not said_clean(r.stdout)


def test_only_walk_skipped_entries_is_still_nothing(base):
    # --worktree pins the walk: how git words a dangling gitdir pointer varies by version
    # (2.46 "not a git repository" -> walk; newer -> probe failure -> refuse), so a default
    # scan of this fixture is version-dependent. The walk's skip accounting is what is tested.
    real = ceiling = base
    write(Path(real, "__pycache__", "m.txt"), LEAK)
    write(Path(real, ".git"), "gitdir: elsewhere\n")  # a worktree pointer file, never published
    r = run(real, "--worktree", ceiling=ceiling)
    assert r.returncode == 2, r.stdout + r.stderr
    assert "SCANNED NOTHING" in r.stdout and "skipped 2 entries" in r.stdout
    write(Path(real, "logo.png"), "binary-ish")  # no extension is skipped any more
    assert run(real, "--worktree", ceiling=ceiling).returncode == 0


def test_dangling_gitdir_pointer_never_reports_a_leak_clean(base):
    # Version-independent: default mode either walks (finds the leak, exit 1) or refuses
    # the probe (exit 2); it must never exit 0 with a leak present.
    real = ceiling = base
    write(Path(real, ".git"), "gitdir: elsewhere\n")
    write(Path(real, "notes.md"), LEAK)
    r = run(real, ceiling=ceiling)
    assert r.returncode in (1, 2), r.stdout + r.stderr
    assert not said_clean(r.stdout)


def test_summary_states_counts_on_clean_and_on_leak(base):
    real = ceiling = base
    write(Path(real, "a.md"), CLEAN)
    write(Path(real, "b.md"), CLEAN)
    r = run(real, ceiling=ceiling)
    assert r.returncode == 0
    assert "2 file(s) and" in r.stdout and "6 public + 0 private rules" in r.stdout
    write(Path(real, "c.md"), LEAK)
    r = run(real, ceiling=ceiling)
    assert r.returncode == 1
    assert "LEAKS FOUND in 1 of 3 file(s)" in r.stdout
    assert "6 public + 0 private rules" in r.stdout
    assert "c.md: aws-key:" in r.stdout


def test_private_rule_count_is_reported(base):
    real = ceiling = base
    write(Path(real, "a.md"), CLEAN)
    write(Path(real, ".leakscan-private"),
          '[{"name": "lit", "pattern": "\\\\bzqxlit\\\\b", "sample": "a zqxlit here"}]')
    r = run(real, ceiling=ceiling)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "6 public + 1 private rules" in r.stdout.splitlines()[-1]
    write(Path(real, "b.md"), "mentions zqxlit by name\n")
    r = run(real, ceiling=ceiling)
    assert r.returncode == 1 and "b.md: lit:zqxlit" in r.stdout


# (d) in git: scan what git would publish; --worktree keeps the full walk; outside git, walk.

@pytest.fixture
def repo(base):
    real = ceiling = base
    d = os.path.join(real, "repo")
    write(Path(d, ".gitignore"), "local/\n")
    write(Path(d, "tracked.md"), CLEAN)
    git(d, "init", "-q")
    git(d, "add", ".gitignore", "tracked.md")
    return d, ceiling


def test_git_mode_skips_gitignored_files(repo):
    d, ceiling = repo
    write(Path(d, "local", "mined.json"), LEAK)
    r = run(d, ceiling=ceiling)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "git publish set" in r.stdout and "history NOT scanned" in r.stdout
    assert "2 file(s) and" in r.stdout  # .gitignore + tracked.md


def test_git_mode_still_catches_tracked_and_untracked_unignored(repo):
    d, ceiling = repo
    write(Path(d, "new-note.md"), LEAK)  # untracked, not ignored: `git add -A` would ship it
    r = run(d, ceiling=ceiling)
    assert r.returncode == 1 and "new-note.md: aws-key:" in r.stdout
    os.remove(Path(d, "new-note.md"))
    write(Path(d, "tracked.md"), LEAK)  # tracked file modified in the working tree
    r = run(d, ceiling=ceiling)
    assert r.returncode == 1 and "tracked.md: aws-key:" in r.stdout


def test_worktree_flag_walks_gitignored_files(repo):
    d, ceiling = repo
    write(Path(d, "local", "mined.json"), LEAK)
    r = run(d, "--worktree", ceiling=ceiling)
    assert r.returncode == 1, r.stdout + r.stderr
    assert "local/mined.json: aws-key:" in r.stdout
    assert "--worktree" in r.stdout


def test_git_mode_all_ignored_is_scanned_nothing(repo):
    d, ceiling = repo
    write(Path(d, "local", "mined.json"), CLEAN)
    r = run(os.path.join(d, "local"), ceiling=ceiling)
    assert r.returncode == 2 and "SCANNED NOTHING" in r.stdout and "--worktree" in r.stdout
    assert run(os.path.join(d, "local"), "--worktree", ceiling=ceiling).returncode == 0


def test_outside_git_walks_everything(base):
    real = ceiling = base
    d = os.path.join(real, "plain")
    write(Path(d, ".gitignore"), "local/\n")  # no repository, so nothing is ignored
    write(Path(d, "local", "mined.json"), LEAK)
    r = run(d, ceiling=ceiling)
    assert r.returncode == 1, r.stdout + r.stderr
    assert "not a git work tree" in r.stdout
    write(Path(d, "local", "mined.json"), CLEAN)
    r = run(d, ceiling=ceiling)
    assert r.returncode == 0 and "2 file(s) and" in r.stdout


# (e) review fixes. Each test first reproduces the reviewer's false clean, then the control.

AKIA = "".join(["AKIA", "IOSFODNN7", "EXAMPLE"])
HOME = "/" + "home/someone/private"  # a banned home path, assembled so this file stays clean
LIT_RULE = '[{"name": "lit", "pattern": "\\\\bzqxlit\\\\b", "sample": "a zqxlit here"}]'


@pytest.fixture
def prepo(base):
    """A repository whose private list is present and gitignored, as a maintainer has it."""
    d = os.path.join(base, "prepo")
    write(Path(d, ".gitignore"), ".leakscan-private\nlocal/\n")
    write(Path(d, ".leakscan-private"), LIT_RULE)
    write(Path(d, "clean.md"), CLEAN)
    git(d, "init", "-q")
    git(d, "add", ".gitignore", "clean.md")
    return d, base


def test_b1_no_listed_file_is_skipped_by_dir_extension_or_basename(repo):
    d, ceiling = repo
    for rel in ("node_modules/public.md", "diagram.pdf", "docs/leakscan.py"):
        write(Path(d, rel), LEAK)
        git(d, "add", "-f", rel)
    r = run(d, ceiling=ceiling)
    assert r.returncode == 1, r.stdout + r.stderr
    for rel in ("node_modules/public.md", "diagram.pdf", "docs/leakscan.py"):
        assert f"{rel}: aws-key:" in r.stdout
    for rel in ("node_modules/public.md", "diagram.pdf", "docs/leakscan.py"):
        write(Path(d, rel), CLEAN)
        git(d, "add", rel)
    r = run(d, ceiling=ceiling)
    assert r.returncode == 0 and "5 file(s) and" in r.stdout, r.stdout


def test_b1_publishable_private_list_fails_and_ignored_one_is_loaded(prepo):
    d, ceiling = prepo
    r = run(d, ceiling=ceiling)  # control: ignored list loads and does not enter the scan
    assert r.returncode == 0 and "6 public + 1 private rules" in r.stdout, r.stdout + r.stderr
    assert "2 file(s) and" in r.stdout
    git(d, "add", "-f", ".leakscan-private")  # force-tracked: it would publish the literals
    r = run(d, ceiling=ceiling)
    assert r.returncode == 1 and ".leakscan-private: private-list:" in r.stdout
    assert "zqxlit" not in r.stdout.split("LEAKS FOUND")[1]  # the literals are never echoed
    git(d, "rm", "-q", "--cached", ".leakscan-private")
    write(Path(d, ".gitignore"), "local/\n")  # untracked but not ignored: `git add -A` ships it
    git(d, "add", ".gitignore")
    assert run(d, ceiling=ceiling).returncode == 1


def _self_repo(base: str, extra: str = "", at: str = "tools/leakscan.py") -> str:
    d = os.path.join(base, "selfrepo")
    write(Path(d, ".gitignore"), ".leakscan-private\n")
    write(Path(d, "clean.md"), CLEAN)
    write(Path(d, at), Path(SCRIPT).read_text(encoding="utf-8") + extra)
    git(d, "init", "-q")
    git(d, "add", ".")
    return d


def test_b1_scanner_source_is_scanned_and_only_exact_samples_are_exempt(base):
    d = _self_repo(base)
    r = run(d, ceiling=base)  # control: the verbatim scanner passes with only its samples blanked
    assert r.returncode == 0, r.stdout + r.stderr
    assert "planted public-rule sample(s) in tools/leakscan.py blanked" in r.stdout
    write(Path(d, ".leakscan-private"), LIT_RULE)
    assert run(d, ceiling=base).returncode == 0
    with open(Path(d, "tools", "leakscan.py"), "a", encoding="utf-8") as fh:
        fh.write("# reviewed by zqxlit\n")  # a private literal in the scanner itself
    r = run(d, ceiling=base)
    assert r.returncode == 1 and "tools/leakscan.py: lit:zqxlit" in r.stdout, r.stdout


def test_b1_sample_blanking_cannot_hide_a_private_literal(base):
    d = _self_repo(base)
    # a private literal that sits INSIDE a planted public sample is still caught
    write(Path(d, ".leakscan-private"),
          '[{"name": "who", "pattern": "\\\\bsomeone\\\\b", "sample": "ask someone else"}]')
    r = run(d, ceiling=base)
    assert r.returncode == 1 and "tools/leakscan.py: who:someone" in r.stdout, r.stdout


def test_b1_non_sample_structural_hit_in_scanner_is_caught(base):
    d = _self_repo(base, extra="# log at " + HOME + "\n")
    r = run(d, ceiling=base)
    assert r.returncode == 1 and "tools/leakscan.py: home-path:" in r.stdout, r.stdout


def test_b1_exemption_is_exact_path_not_basename(base):
    d = _self_repo(base, at="docs/leakscan.py")
    r = run(d, ceiling=base)
    assert r.returncode == 1 and "docs/leakscan.py: " in r.stdout, r.stdout
    assert "blanked" not in r.stdout


def test_b2_dangling_symlink_blob_is_scanned(repo):
    d, ceiling = repo
    os.symlink(HOME, os.path.join(d, "pointer"))
    git(d, "add", "pointer")
    r = run(d, ceiling=ceiling)
    assert r.returncode == 1 and "pointer: home-path:" in r.stdout, r.stdout + r.stderr
    assert "1 symlink(s) as target strings" in r.stdout
    os.remove(os.path.join(d, "pointer"))
    os.symlink("tracked.md", os.path.join(d, "pointer"))
    git(d, "add", "pointer")
    r = run(d, ceiling=ceiling)
    assert r.returncode == 0 and "1 symlink(s)" in r.stdout, r.stdout


def test_b2_live_symlink_is_never_followed(repo):
    d, ceiling = repo
    outside = os.path.join(os.path.dirname(d), "outside.md")
    write(Path(outside), LEAK)  # outside the tree: never published, never read
    os.symlink("../outside.md", os.path.join(d, "out"))
    r = run(d, ceiling=ceiling)  # untracked, not ignored link
    assert r.returncode == 0 and "1 symlink(s)" in r.stdout, r.stdout
    os.remove(os.path.join(d, "out"))
    os.symlink(outside.replace(os.path.dirname(d), "/" + "Users/someone"), os.path.join(d, "out"))
    assert run(d, ceiling=ceiling).returncode == 1  # the target STRING is what ships


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads mode-000 files")
def test_b3_unreadable_listed_file_exits_2(repo):
    d, ceiling = repo
    blocked = os.path.join(d, "blocked.md")
    write(Path(blocked), CLEAN)
    git(d, "add", "blocked.md")
    os.chmod(blocked, 0)
    try:
        r = run(d, ceiling=ceiling)
        assert r.returncode == 2 and "UNREADABLE: 1 listed path(s)" in r.stdout, r.stdout
        assert "blocked.md: working-tree copy unreadable" in r.stdout and not said_clean(r.stdout)
        write_mode = os.path.join(d, "fresh.md")  # untracked unreadable: same
        write(Path(write_mode), CLEAN)
        os.chmod(write_mode, 0)
        assert run(d, ceiling=ceiling).returncode == 2
        os.chmod(write_mode, 0o644)
    finally:
        os.chmod(blocked, 0o644)
    assert run(d, ceiling=ceiling).returncode == 0


def test_b3_missing_working_file_still_scans_its_index_blob(repo):
    d, ceiling = repo
    write(Path(d, "gone.md"), LEAK)
    git(d, "add", "gone.md")
    os.remove(os.path.join(d, "gone.md"))  # deleted, not staged: `git commit` still ships it
    r = run(d, ceiling=ceiling)
    assert r.returncode == 1 and "gone.md: aws-key:" in r.stdout, r.stdout
    git(d, "rm", "-q", "--cached", "gone.md")  # a staged deletion ships nothing
    assert run(d, ceiling=ceiling).returncode == 0


def test_s1_staged_leak_with_redacted_working_copy_is_caught(repo):
    d, ceiling = repo
    write(Path(d, "tracked.md"), LEAK)
    git(d, "add", "tracked.md")
    write(Path(d, "tracked.md"), CLEAN)  # working copy redacted, index still holds the leak
    r = run(d, ceiling=ceiling)
    assert r.returncode == 1 and "tracked.md: aws-key:" in r.stdout, r.stdout
    git(d, "add", "tracked.md")
    assert run(d, ceiling=ceiling).returncode == 0


@pytest.mark.parametrize("content", [
    "[{not json",
    '[{"name": "lit", "pattern": "zqxlit"}]',                      # entry lacks sample
    '{"name": "lit", "pattern": "zqxlit", "sample": "zqxlit"}',   # not a list
    "[]",                                                          # zero rules
    '["zqxlit"]',                                                  # entry not an object
    '[{"name": "lit", "pattern": "(zqxlit", "sample": "zqxlit"}]',  # does not compile
    '[{"name": "home-path", "pattern": "zqxlit", "sample": "zqxlit"}]',  # shadows a public rule
], ids=["bad-json", "no-sample", "not-a-list", "empty", "not-object", "bad-regex", "dup-name"])
def test_b4_present_broken_private_list_exits_2(prepo, content):
    d, ceiling = prepo
    write(Path(d, "literal.md"), "mentions zqxlit by name\n")
    write(Path(d, ".leakscan-private"), content)
    r = run(d, ceiling=ceiling)
    assert r.returncode == 2, r.stdout + r.stderr
    assert "not reporting clean" in r.stderr and not said_clean(r.stdout)


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads mode-000 files")
def test_b4_unreadable_private_list_exits_2_and_valid_list_loads(prepo):
    d, ceiling = prepo
    write(Path(d, "literal.md"), "mentions zqxlit by name\n")
    r = run(d, ceiling=ceiling)  # control: a valid list loads its rule and catches the literal
    assert r.returncode == 1 and "6 public + 1 private rules" in r.stdout
    assert "private rules: 1 loaded from" in r.stdout
    os.chmod(os.path.join(d, ".leakscan-private"), 0)
    try:
        r = run(d, ceiling=ceiling)
        assert r.returncode == 2 and "unreadable" in r.stderr, r.stdout + r.stderr
    finally:
        os.chmod(os.path.join(d, ".leakscan-private"), 0o644)
    os.remove(os.path.join(d, ".leakscan-private"))  # absent is legitimately structural-only
    r = run(d, ceiling=ceiling)
    assert r.returncode == 0 and "note: no .leakscan-private" in r.stdout


@pytest.mark.parametrize("data", [
    LEAK.encode("utf-16-le"),             # no BOM
    LEAK.encode("utf-16"),                # BOM-marked
    b"\x00\xff" + LEAK.encode("ascii"),  # ASCII inside binary bytes
], ids=["utf16-no-bom", "utf16-bom", "ascii-in-binary"])
def test_s2_binary_and_utf16_content_is_scanned_and_counted(repo, data):
    d, ceiling = repo
    Path(d, "blob.bin").write_bytes(data)
    r = run(d, ceiling=ceiling)
    assert r.returncode == 1 and "blob.bin: aws-key:" in r.stdout, r.stdout
    Path(d, "blob.bin").write_bytes(b"\x00\xff\x10" + CLEAN.encode("utf-16-le"))
    r = run(d, ceiling=ceiling)
    assert r.returncode == 0 and "1 binary (raw bytes only)" in r.stdout, r.stdout


def test_s3_subdirectory_root_scans_subtree_with_the_top_private_list(prepo):
    d, ceiling = prepo
    write(Path(d, "export", "page.md"), "mentions zqxlit by name\n")
    write(Path(d, "outside.md"), LEAK)  # outside the requested subtree
    r = run(os.path.join(d, "export"), ceiling=ceiling)
    assert r.returncode == 1 and "6 public + 1 private rules" in r.stdout, r.stdout
    assert "export/page.md: lit:zqxlit" in r.stdout and "outside.md" not in r.stdout
    assert "subtree export of repository" in r.stdout
    write(Path(d, "export", "page.md"), CLEAN)
    assert run(os.path.join(d, "export"), ceiling=ceiling).returncode == 0


def test_s4_submodules_are_counted_not_scanned(repo):
    d, ceiling = repo
    child = os.path.join(d, "child")
    write(Path(child, "inner.md"), LEAK)
    git(child, "init", "-q")
    r = run(d, ceiling=ceiling)  # untracked embedded repository
    assert r.returncode == 0 and "1 submodule(s) not scanned" in r.stdout, r.stdout
    git(child, "add", ".")
    git(child, "-c", "user.name=t", "-c", "user.email=t" + "@" + "t.invalid", "commit", "-qm", "c")
    git(d, "add", "child")  # a gitlink: the parent publishes only the commit id
    r = run(d, ceiling=ceiling)
    assert r.returncode == 0 and "1 submodule(s) not scanned" in r.stdout, r.stdout


def test_s5_publishable_path_names_are_scanned(repo):
    d, ceiling = repo
    name = "someone" + "@" + "example.com.md"
    write(Path(d, name), CLEAN)
    r = run(d, ceiling=ceiling)
    assert r.returncode == 1 and "bare-email (in path name):" in r.stdout, r.stdout
    os.rename(os.path.join(d, name), os.path.join(d, "contact.md"))
    assert run(d, ceiling=ceiling).returncode == 0


def test_n1_odd_path_is_one_escaped_record(repo):
    d, ceiling = repo
    write(Path(d, "two\nlines.md"), LEAK)
    r = run(d, ceiling=ceiling)
    assert r.returncode == 1
    assert '  "two\\nlines.md": aws-key:' in r.stdout, r.stdout


def test_n2_git_missing_and_git_failing_are_labelled_apart(repo, base):
    d, ceiling = repo
    r = run(d, ceiling=ceiling, PATH="")  # inside a work tree: refuse (E1), never degrade
    assert r.returncode == 2 and "git unavailable" in r.stderr, r.stdout + r.stderr
    assert not said_clean(r.stdout)
    plain = os.path.join(base, "plain")
    write(Path(plain, "notes.md"), CLEAN)
    r = run(plain, ceiling=base, PATH="")  # no repository anywhere: a walk is honest
    assert r.returncode == 0 and "git unavailable" in r.stdout, r.stdout + r.stderr
    bad = os.path.join(base, "bad.gitconfig")
    write(Path(bad), "[core\n")  # git refuses to start: not the same as "not a repository"
    r = run(d, ceiling=ceiling, GIT_CONFIG_GLOBAL=bad)
    assert r.returncode == 2 and "git probe failed" in r.stderr, r.stdout + r.stderr
    assert "git publish set" in run(d, ceiling=ceiling).stdout
    r = run(d, "--worktree", ceiling=ceiling, GIT_CONFIG_GLOBAL=bad)  # the escape hatch works
    assert r.returncode == 0 and "--worktree" in r.stdout, r.stdout + r.stderr


# E1/E2 (re-verification): missing git never passes an unread index; a file that
# replaces a submodule checkout is what `git add -A` would publish.

def test_e1_missing_git_inside_a_repo_cannot_pass_a_staged_leak(repo):
    d, ceiling = repo
    write(Path(d, "notes.md"), LEAK)
    git(d, "add", "notes.md")
    write(Path(d, "notes.md"), CLEAN)  # redacted on disk, still leaking in the index
    assert run(d, ceiling=ceiling).returncode == 1
    r = run(d, ceiling=ceiling, PATH="")
    assert r.returncode == 2 and not said_clean(r.stdout), r.stdout + r.stderr
    r = run(d, "--worktree", ceiling=ceiling, PATH="")  # explicit hygiene walk still runs
    assert r.returncode == 0 and "--worktree" in r.stdout, r.stdout + r.stderr


@pytest.mark.parametrize("kind", ["file", "symlink"])
def test_e2_working_replacement_of_a_gitlink_is_scanned(repo, kind):
    d, ceiling = repo
    child = os.path.join(d, "child")
    write(Path(child, "inner.md"), CLEAN)
    git(child, "init", "-q")
    git(child, "add", ".")
    git(child, "-c", "user.name=t", "-c", "user.email=t" + "@" + "t.invalid", "commit", "-qm", "c")
    git(d, "add", "child")
    r = run(d, ceiling=ceiling)
    assert r.returncode == 0 and "1 submodule(s) not scanned" in r.stdout, r.stdout
    subprocess.run(["rm", "-rf", child], check=True)
    if kind == "file":
        write(Path(child), LEAK)
    else:
        os.symlink("/Users/" + "someone/secret", child)
    r = run(d, ceiling=ceiling)
    assert r.returncode == 1 and "child" in r.stdout, r.stdout + r.stderr
    assert "0 submodule(s) not scanned" in r.stdout, r.stdout

