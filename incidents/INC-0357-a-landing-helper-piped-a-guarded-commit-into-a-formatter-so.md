---
id: INC-0357
title: A landing helper piped a guarded commit into a formatter, so the guard's failure did not stop the cleanup
date: 2026-11-01
classes: [tooling-paths, vcs-destruction]
severity: low
status: fixed
topic: tooling-paths/chain-ran-on-after-failure
occurrences: 6
---

# INC-0357 - A landing helper piped a guarded commit into a formatter, so the guard's failure did not stop the cleanup

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [A shell chain ran on after a failed step, or a refusal sank safe steps](../catalog/tooling-paths/chain-ran-on-after-failure.md)

**Cost:** Minor: nothing was lost because the operator noticed.

## Signature - how you recognise it

A scrub guard failed, yet the helper went on to delete the source file because the pipeline reported the formatter's zero status.

## What happened

a shell helper ran a copy, then a scrub-and-commit script piped into "tail -1", then a cleanup that deletes the source file from the author's worktree; the scrub failed on two absolute paths, but the pipeline's status was the formatter's (zero), so the cleanup ran and the only copy left was an uncommitted file in the main checkout; nothing was lost because the operator noticed

## Root cause

the guarded step was piped into a formatter, so the chain saw the formatter's exit status and the guard's failure could not stop the later destructive step

## Why it was hard to see

The output looked normal and the chain exited zero; the guard's failure showed only in text the formatter cut away.

## Fix

Capture the guarded step's output in a variable and return on its own nonzero status before printing or cleaning

## Verification

Checked by the person who reported it. Not checked: whether the new rule prevents recurrence.

## Transferable rule

> Never pipe a gating command into a formatter in a chain whose later steps destroy the input; check the gate's own exit status

## Recurrences

Occurrences: 6. Repeats of this failure are recorded here instead of as new incidents.

- [INC-0480](./INC-0480-a-push-gate-that-piped-the-test-run-into-a-trimming-command.md) - 2026-11-02 - A push gate that piped the test run into a trimming command would have pushed even if the tests had failed
- [INC-0623](./INC-0623-a-helper-piped-to-tail-and-followed-by-ran-the-next-step-alt.md) - 2026-11-04 - A helper piped to tail and followed by && ran the next step although the helper failed, because a pipeline's status is its last command's
- 2026-11-29 - A merge check labelled a pipeline's last-stage exit status as the search status. Reading the empty output exposed the discrepancy; use the result or status of the stage that matters.
- 2026-11-29 - A vendor-word search was piped through a line limiter, whose exit status was printed as the search status. The lead reran the search and reported its own status.
- 2026-11-29 - After a piped validator call, the printed zero came from the line filter, not from the validator that produced the traceback. The lead read the traceback and reran without the pipe. Capture the validator output and its own status separately.

## Related

[INC-0347](./INC-0347-a-final-print-in-a-wrapper-replaced-the-command-s-failure-wi.md) [INC-0280](./INC-0280-never-chain-a-write-after-a-diagnostic.md) [INC-0162](./INC-0162-a-chained-amend-reworded-the-previous-commit-after-a-failed.md) [INC-0254](./INC-0254-raw-evidence-was-deleted-with-the-scratch-area.md) [INC-0362](./INC-0362-a-landing-loop-written-for-one-shell-s-arrays-ran-under-anot.md) [INC-0364](./INC-0364-a-hand-written-landing-chain-swallowed-a-failed-post-commit.md)
