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


def run(*args: str, cwd: str | None = None, ceiling: str | None = None):
    env = dict(os.environ)
    if ceiling:  # stop git discovering a repository above the test directory
        env["GIT_CEILING_DIRECTORIES"] = ceiling
    return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True,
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
    assert "clean: no banned tokens in 1 file(s) scanned" in r.stdout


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
    assert "SCANNED NOTHING: 0 file(s) scanned" in r.stdout
    assert "6 public + 0 private rules" in r.stdout
    assert not said_clean(r.stdout)


def test_only_skipped_files_is_still_nothing(base):
    real = ceiling = base
    write(Path(real, "logo.png"), "binary-ish")
    write(Path(real, "__pycache__", "m.txt"), LEAK)
    write(Path(real, ".leakscan-private"), "[]")
    r = run(real, ceiling=ceiling)
    assert r.returncode == 2, r.stdout + r.stderr
    assert "SCANNED NOTHING" in r.stdout


def test_summary_states_counts_on_clean_and_on_leak(base):
    real = ceiling = base
    write(Path(real, "a.md"), CLEAN)
    write(Path(real, "b.md"), CLEAN)
    r = run(real, ceiling=ceiling)
    assert r.returncode == 0
    assert "2 file(s) scanned" in r.stdout and "6 public + 0 private rules" in r.stdout
    write(Path(real, "c.md"), LEAK)
    r = run(real, ceiling=ceiling)
    assert r.returncode == 1
    assert "LEAKS FOUND in 1 of 3 file(s) scanned" in r.stdout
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
    assert "what git would publish" in r.stdout
    assert "2 file(s) scanned" in r.stdout  # .gitignore + tracked.md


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
    assert os.path.join("local", "mined.json") + ": aws-key:" in r.stdout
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
    assert r.returncode == 0 and "2 file(s) scanned" in r.stdout
