# AGENTS.md - operating manual for agents

This repository is a corpus of post-mortems from autonomous agent loops. Use it to avoid
repeating a known failure, and to record a new one without duplicating an old one. The
single source of truth is `tools/corpus.py`. From it `tools/build.py` generates `incidents/`,
`catalog/`, `data/`, `RULES.md`, `TAXONOMY.md` and the marked regions of `README.md` and this
file; the rest of the prose, the tools and the tests are hand-written.

Every command below runs from the repository root. Elsewhere, set `AFM_ROOT` to your checkout:

- call each tool by path: `python3 "$AFM_ROOT/tools/afm.py" route "..."`; `build.py` and
  `sync_repo_meta.py` work the same way.
- the scanner takes the checkout as its positional root (there is no `--repo` flag):
  `python3 "$AFM_ROOT/tools/leakscan.py" "$AFM_ROOT"`. A subdirectory root scans its
  subtree; the private list comes from the repository top.
- tests: `uv run --directory "$AFM_ROOT" --with pytest python -m pytest tests -q`, or
  `python3 -m pytest tests -q` from the root if pytest is installed. afm.py is stdlib-only.

<!-- BEGIN GENERATED: agents-stats -->
- Incidents: 723 (676 canonical, 47 recurrence records, 142 dated repeat entries, 865 occurrences in total).
- Failure classes: 18; topics: 54; practices: 5.
- Highest occurrence count: 12 (INC-0666).
<!-- END GENERATED: agents-stats -->

## Read protocol

Never load these whole: `RULES.md`, `TAXONOMY.md`, `data/incidents.json`, `tools/corpus.py`,
or a listing of `incidents/`. Each costs tens of thousands of tokens and most of it is noise
for your question.

1. **CLI first.** `tools/afm.py` is stdlib-only:
   - `python3 tools/afm.py route "what you observe"` - the best catalog nodes for a symptom.
   - `python3 tools/afm.py search "text" [-k 8] [--class C]` - ranked incidents with their rules.
   - `python3 tools/afm.py show INC-0042 [--rule]` - one incident page, or only its rule.
   - `python3 tools/afm.py top [-n 20]` - the failures that happen most.
2. **Else walk the tree.** Start at [catalog/README.md](catalog/README.md), pick the class
   whose "you are probably here if" matches what you SEE, then the topic whose "go here if"
   matches, then the incident page. Every node is small enough to read whole.
3. **Standing guidance for a prompt:** load [catalog/CORE.md](catalog/CORE.md) (bounded,
   prompt-sized) - never `RULES.md`, which is the complete list and is not.
4. Phrase queries as symptoms ("gate green on broken code"), not as this repo's vocabulary.

## Write protocol

1. **Sync first.** `git fetch origin` and rebase onto `origin/main` before you mint anything.
2. **Dedupe check.** Run
   `python3 tools/afm.py check "draft title + signature + root cause"` and read the top 3
   candidates' pages; if they are off-topic, refine the query once and read its top 3. The
   output is a ranked list, not a verdict: lexical similarity cannot tell a repeat from a
   neighbour, so you decide.
3. **Same mechanism AND same rule** as a candidate: it is a repeat. Do NOT mint an id.
   Append to the CANONICAL: if the candidate has `recurrence_of`, follow it. Add an entry to
   the canonical's `recurrences` list in `tools/corpus.py`:
   `{"date": "YYYY-MM-DD", "note": "what recurred and where, max 300 chars", "evidence": [...]}`
   (`evidence` optional). The note carries THIS occurrence's consequence and what was
   verified; never rewrite the canonical's cost or severity. Same topic or similar wording
   is NOT enough; if the rule that would have prevented it differs, it is a new incident.
4. **Otherwise a new incident.** `python3 tools/afm.py template` prints a skeleton to paste
   at the end of the last batch in `tools/corpus.py`. Its id is `afm.py next-id`: one past
   the largest id in `tools/corpus.py`, `data/incidents.json` and `origin/main`; it reserves
   nothing, and it refuses while the corpus ids have a gap (repair that first, never refill
   a hole). Required (`tools/build.py` REQUIRED), each a non-empty string: id, title, date,
   severity (low, medium, high, critical), status (fixed, mitigated, open, structural; an
   unshipped fix is never fixed), cost, signature, what, root_cause, why_hard, fix,
   verification, rule; and `classes`, a non-empty list whose first entry is the HOME class:
   it decides where the incident lives. The `rule` is one imperative line, max 400 characters.
5. **Topic.** If the home class has topics (its catalog node shows a Topics table), set
   `"topic": "{class}/{slug}"`. `afm.py route` suggests, it does not assign: read each
   topic's go-here-if or class routing text (route prints them) and choose by mechanism.
   At most 3 home incidents per topic class may stay at class level. Only a class with
   more than 22 home incidents has topics; each topic holds 6 to 25 home records
   (recurrence records count) and is never empty. A new topic is registered in `TOPICS` in `tools/corpus.py` (title max 70,
   go_here_if max 200, rule max 400); the build refuses one that breaks these limits.
6. **Never** set `recurrence_of` on a new record: it exists for historical duplicates that
   already have an id. It must point at an earlier canonical in the same class and topic.
7. **Build and verify:** `python3 tools/build.py`, then `python3 -m pytest tests -q`, then
   `python3 tools/leakscan.py .` (the scan root is the positional argument). Commit the
   corpus edit together with every regenerated file.

## Provenance rules

- Text is GENERIC: describe the failure mode, not one codebase. Never name an employer, an
  internal or private system, a private repository, a person, or a machine-local path, in
  any field. The leak scanner enforces the structural part; the rest is on you.
- `evidence` may cite PUBLIC repositories and public third-party projects only, each with a
  line saying what the link shows.
- Costs are honest estimates ("about 5 hours of silent stall"), not marketing numbers.
- `verification` says what was checked AND what was not.
- Never edit a generated file by hand (`incidents/`, `catalog/`, `data/`, `RULES.md`,
  `TAXONOMY.md`, the generated regions of `README.md` and this file). Edit the corpus and rebuild.

## Push checklist

1. `git fetch origin` and rebase. Re-check ids after the rebase: two sessions once minted
   the same id. Published ids are immutable: on a collision renumber only your unpublished
   records and their references; never refill a gap.
2. `python3 tools/build.py` leaves no diff and no untracked file (`git status --porcelain`
   is empty after committing).
3. `python3 -m pytest tests -q` is green.
4. `python3 tools/leakscan.py .` exits 0. It scans what git would publish NOW: index blob
   and working copy of every tracked file, untracked files not ignored, path names;
   symlinks as target strings, binaries as raw bytes (counted). NOT history or submodule
   contents: a leak committed then redacted still ships in the older commit, so rewrite it
   out and read `git log -p origin/main..` before pushing. Last line: `clean: no banned
   tokens in N file(s) ... under ROOT (...; P public + Q private rules)`: ROOT is your
   checkout, N > 0, and it says `git publish set` (a walk is hygiene, never the gate). Exit 2 means the scan proved nothing (bad flag or root, failed git probe
   or self-test, an unreadable listed file, zero files read, or a `.leakscan-private` that
   is present but unreadable, invalid or empty). Q = 0 is structural-only (no list at the
   repository top): say so in your commit or PR verification. The maintainer runs the
   private gate before publishing; never copy the private list into a clone (a
   publishable one fails the scan).
5. Commit identity is the repository-local noreply address: check `git config user.email`
   before committing, never rely on a global identity.
6. If counts changed, `python3 tools/sync_repo_meta.py` prints the repository description.
   `--apply --repo OWNER/NAME` edits it on GitHub: a maintainer action against the named
   public repository, never run from a scratch clone.
