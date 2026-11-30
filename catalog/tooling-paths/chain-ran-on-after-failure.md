# A shell chain ran on after a failed step, or a refusal sank safe steps

[Catalog](../README.md) / [tooling-paths](README.md) / chain-ran-on-after-failure

**Go here if:** A commit, push or cleanup ran although an earlier edit or check failed; the chain saw the formatter's status; a script died in an unrehearsed step; an approval refusal discarded bundled edits.

**Rule:** Validate every precondition before the first write, join dependent steps with && (never ; or a pipe into a formatter), print each step's exit status, put external and destructive writes last, split the chain at every approval boundary, and dry-run the WHOLE script on scratch copies.

9 incidents, 16 occurrences. Ordered by occurrences, then severity, then id.

## Incidents

### [INC-0357](../../incidents/INC-0357-a-landing-helper-piped-a-guarded-commit-into-a-formatter-so.md) - A landing helper piped a guarded commit into a formatter, so the guard's failure did not stop the cleanup
- occurrences 6, severity low, status fixed
- **Signature:** A scrub guard failed, yet the helper went on to delete the source file because the pipeline reported the formatter's zero status.
- **Rule:** Never pipe a gating command into a formatter in a chain whose later steps destroy the input; check the gate's own exit status
- **Recurrences:**
  - [INC-0480](../../incidents/INC-0480-a-push-gate-that-piped-the-test-run-into-a-trimming-command.md) - 2026-11-02 - A push gate that piped the test run into a trimming command would have pushed even if the tests had failed
  - [INC-0623](../../incidents/INC-0623-a-helper-piped-to-tail-and-followed-by-ran-the-next-step-alt.md) - 2026-11-04 - A helper piped to tail and followed by && ran the next step although the helper failed, because a pipeline's status is its last command's
  - 2026-11-29 - A merge check labelled a pipeline's last-stage exit status as the search status. Reading the empty output exposed the discrepancy; use the result or status of the stage that matters.
  - 2026-11-29 - A vendor-word search was piped through a line limiter, whose exit status was printed as the search status. The lead reran the search and reported its own status.
  - 2026-11-29 - After a piped validator call, the printed zero came from the line filter, not from the validator that produced the traceback. The lead read the traceback and reran without the pipe. Capture the validator output and its own status separately.

### [INC-0051](../../incidents/INC-0051-a-fallible-edit-script-followed-by-a-semicolon-let-the-commi.md) - A fallible edit script followed by a semicolon let the commit run on a partial result
- occurrences 4, severity low, status fixed
- **Signature:** A script that writes several files is followed by a commit joined with a semicolon, and the script's output contains a traceback.
- **Rule:** Validate all preconditions before the first write, and never let a later step run after an earlier one failed: join dependent steps with a short-circuit and, not a semicolon.
- **Recurrences:**
  - 2026-11-27 - A four-file update failed an assertion after one write. The next shell command still committed the partial result under a message describing all four files; the traceback and the commit contents exposed the mismatch.
  - 2026-11-29 - A script assertion stopped a short-circuit chain before its directory change, but semicolon-separated commands ran from the wrong directory. The read-only commands printed usage text, exposing the problem; no harm was reported.
  - 2026-11-29 - A size check failed after the first file of a multi-file update had changed. The short-circuit correctly stopped the commit this time, but the assertion still left partial local changes; the retry had to account for the file already changed.

### [INC-0050](../../incidents/INC-0050-bundling-safe-local-steps-with-an-approval-gated-step-loses.md) - Bundling safe local steps with an approval-gated step loses the local steps when the gate refuses
- occurrences 2, severity low, status fixed
- **Signature:** A single shell command performs an edit, a commit and a push, and the push is subject to a per-call human approval rule.
- **Rule:** Never bundle unattended-safe steps with a step that needs a human's approval. Split the chain at the approval boundary so a refusal costs only the gated step.
- **Recurrences:**
  - 2026-11-29 - A compound publish command expired unrun when a whole-command push guard matched an unrelated option in the trailing readback. The refusal named the rule; a state check before retrying found nothing staged or committed. Run the push on its own.

### [INC-0294](../../incidents/INC-0294-activating-a-replacement-over-the-only-file-in-a-directory-r.md) - Activating a replacement over the only file in a directory removed the directory
- occurrences 1, severity medium, status fixed
- **Signature:** A move failed halfway because removing the sole file removed its parent.
- **Rule:** Before a remove-and-move, check whether the file is alone in its directory, and run pending checks first

### [INC-0364](../../incidents/INC-0364-a-hand-written-landing-chain-swallowed-a-failed-post-commit.md) - A hand-written landing chain swallowed a failed post-commit leak scan and three commits landed on top
- occurrences 1, severity medium, status fixed
- **Signature:** A landing step printed nothing and the chain moved on, although the script it ran had exited non-zero.
- **Rule:** Print the exit status of every commit and check step explicitly (never only on success), run the range leak scan before landing anything on top of a new commit, and use the guarded landing helper, not an ad-hoc chain

### [INC-0046](../../incidents/INC-0046-a-script-with-external-writes-was-only-dry-run-for-its-first.md) - A script with external writes was only dry-run for its first step, and only write-last ordering made its failure harmless
- occurrences 1, severity low, status fixed
- **Signature:** A multi-step script that pushes or resets exits non-zero partway through its first real run, having only been rehearsed on its hardest step.
- **Rule:** In any script that writes externally, order every fallible local step first and every external write last, and dry-run the WHOLE script end to end against scratch copies before the real run, not just its hardest step.

### [INC-0708](../../incidents/INC-0708-a-strict-json-read-made-successful-writes-look-like-a-failed.md) - A strict JSON read made successful writes look like a failed operation
- occurrences 1, severity low, status open
- **Signature:** Three write IDs appear before a JSON traceback from the listing that follows them.
- **Rule:** Run a brittle read separately from writes; check the listing format before strict parsing, or use a parser that accepts its trailing text.
