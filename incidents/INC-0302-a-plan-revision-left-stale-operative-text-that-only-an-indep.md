---
id: INC-0302
title: A plan revision left stale operative text that only an independent review caught
date: 2026-11-01
classes: [spec-and-scope, false-green]
severity: medium
status: fixed
topic: spec-and-scope/records-drift-or-lose-provenance
occurrences: 4
---

# INC-0302 - A plan revision left stale operative text that only an independent review caught

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [A cited baseline, count, line, or digest no longer matches its source](../catalog/spec-and-scope/records-drift-or-lose-provenance.md)

**Cost:** Minor: caught before it shipped.

## Signature - how you recognise it

A revised plan still directed work to a superseded file and carried wrong counts.

## What happened

a revision replaced a file but left an operative sentence naming the superseded one, and a heading count no longer matched its table; both lay outside the lines the revision touched

## Root cause

a revision replaced a file but left an operative sentence naming the superseded one, and a heading count no longer matched its table; both lay outside the lines the revision touched

## Why it was hard to see

The edited lines are right, so the stale lines are not looked at.

## Fix

Have a different reviewer check every operative sentence and count against the replacement

## Verification

Checked by the person who reported it. Not checked: whether the new rule prevents recurrence.

## Transferable rule

> After a revision, check every operative sentence and count against the replacement, using a reviewer who did not write it

## Recurrences

Occurrences: 4. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A correction was made in a document body but not in the document's own review log, where a row still quotes the old words; a cross-model reviewer found it in text that earlier review rounds and the lead's checks had passed.
- 2026-11-29 - A new part was appended to a log row whose earlier part ended with a sentence the new part contradicts; the author reported it, and a third job replaced the sentence.
- 2026-11-29 - A wrong count in a draft brief was first patched by adding a correction inside the sentence, which left the old count operative beside the new one; the writer rewrote the sentence whole before sending.

## Related

[INC-0217](./INC-0217-a-fixed-test-count-in-an-exit-criterion-went-stale.md) [INC-0296](./INC-0296-plan-line-anchors-drifted-with-each-plan-version.md) [INC-0330](./INC-0330-a-runbook-described-steps-its-own-script-s-gate-refused.md) [INC-0338](./INC-0338-a-review-pinned-before-the-fix-reported-findings-that-were-a.md) [INC-0346](./INC-0346-a-ruling-sent-in-a-message-was-never-written-to-the-ruling-l.md) [INC-0358](./INC-0358-a-restated-rule-gained-a-qualifier-the-original-ruling-never.md)
