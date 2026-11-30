---
id: INC-0626
title: A landing subject was written from the lead's expectation of what a plan revision covered, and the author report said less
date: 2026-11-04
classes: [spec-and-scope]
severity: low
status: mitigated
topic: spec-and-scope/claims-outrun-available-evidence
occurrences: 6
---

# INC-0626 - A landing subject was written from the lead's expectation of what a plan revision covered, and the author report said less

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [Claims or instructions say more than the evidence supports](../catalog/spec-and-scope/claims-outrun-available-evidence.md)

**Cost:** A landed commit subject overstated what it landed; history was not rewritten, so an erratum records it.

## Signature - how you recognise it

A commit subject names a wider range than the artifact it lands.

## What happened

The subject of a landing commit said a plan revision records a range of rulings and assignments wider than the revision covers. The author's own report named a narrower range, one assignment and four rulings. The subject was written from expectation, not from the report. A downstream worktree had already fast-forwarded to it, so the ruling recorded an erratum instead of rewriting history, and the remaining items go to the next revision.

## Root cause

The subject was written from what the lead expected the revision to cover.

## Why it was hard to see

The subject read plausible, and the range it overstated was the range of the work in progress.

## Fix

Write the landing subject from the artifact's own header, and record an erratum where history is shared.

## Verification

Checked by the person who reported it. Not checked: whether the new rule prevents recurrence.

## Transferable rule

> Write a landing subject from the artifact's own header or report, not from what you expect it covers.

## Recurrences

Occurrences: 6. Repeats of this failure are recorded here instead of as new incidents.

- [INC-0631](./INC-0631-a-landing-subject-s-assignment-range-was-again-written-from.md) - 2026-11-07 - A landing subject's assignment range was again written from the lead's own brief instead of the author report; the second time
- 2026-11-27 - A plan review log overstated what a work item covered when the author summarized it from memory. The author caught it by rereading the item; quote the item when recording its scope.
- 2026-11-29 - A lead wrote an exact expected count of changed lines (20) into a teammate's brief before running the comparison that gives it; the comparison, run before sending, gave 21. Compute a figure, then write it.
- 2026-11-29 - A lead's coordination note gave a dependency-edge count from memory (43) where the reviewer's count was 37; the figure should have been copied from the report that holds it.
- 2026-11-29 - A lead's draft revision brief named the wrong curator as the one who had reported a slip. Caught by re-reading the brief against the two reports and corrected before sending. Rule: attribute a report from the report itself, opened at the time of writing, not from memory of which thread said it.

## Related

[INC-0593](./INC-0593-a-packet-author-who-could-not-read-the-rulings-file-marked-e.md) [INC-0611](./INC-0611-a-time-label-was-written-in-the-same-script-that-read-the-cl.md)
