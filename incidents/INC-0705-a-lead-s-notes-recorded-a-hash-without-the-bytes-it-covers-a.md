---
id: INC-0705
title: A lead's notes recorded a hash without the bytes it covers, and a verified fact without the command that verified it
date: 2026-11-29
classes: [observability, spec-and-scope]
severity: low
status: open
topic: observability/missing-or-unverifiable-receipts
occurrences: 3
---

# INC-0705 - A lead's notes recorded a hash without the bytes it covers, and a verified fact without the command that verified it

**Catalog:** [root](../catalog/README.md) / [observability](../catalog/observability/README.md) / [Missing evidence keeps findings unverified](../catalog/observability/missing-or-unverifiable-receipts.md)

**Cost:** A recomputed hash did not match the note, and the cause had to be found before the comparison could be trusted; a check of the model a thread ran under could not be repeated, so an approval rests on the spawn-time record and the earlier check. The input does not state a time cost.

## Signature - how you recognise it

A note gives a hash without the exact bytes it covers or the command that printed it, or says a fact was checked without saying how, and a later attempt to repeat the check does not match or cannot be made.

## What happened

Seen twice in a lead's notes. In the first case, the notes recorded a hash next to a byte count as the hash of a document's body; the hash covered the body without its last newline, and the byte count included it. At verification the recomputed hash did not match the note, and the cause had to be found before the comparison could be trusted. A byte-for-byte comparison with the expected file found them equal, and three candidate byte ranges were then hashed. In the second case, the notes said a reviewer's model had been checked against the thread's stored record and did not say how. At approval time five local stores and listings were tried, and none shows the model a thread ran under, so the check could not be repeated; the approval rests on the spawn-time record and the earlier check. This was found by trying to repeat the check before writing the status line.

## Root cause

Both results were recorded without the bytes or the command behind them: the note did not say that the hash excluded the body's last newline, and did not say how the model check was done.

## Why it was hard to see

The note gave the hash next to a byte count as the hash of the document's body, but the hash left out the body's last newline and the byte count included it; and none of the five local stores and listings tried shows the model a thread ran under, so the earlier check could not be repeated.

## Fix

Rule adopted: record with every hash the exact bytes it covers and the command that printed it, write the command that verified a fact beside the fact, and verify by comparing files where both exist. Here the byte-for-byte comparison with the expected file found them equal, and the approval rests on the spawn-time record and the earlier check.

## Verification

Checked: a byte-for-byte comparison with the expected file found them equal, three candidate byte ranges were hashed, and five local stores and listings were tried for the model check. Not stated in the input: whether the model check was later repeated by another means.

## Transferable rule

> Write beside every hash the exact bytes it covers and the command that printed it, and beside every verified fact the command that verified it; where both files exist, verify by comparing them, since a hash in notes is a pointer, not the oracle.

## Recurrences

Occurrences: 3. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A job's per-page fetch list was not kept, so the next job could not name which pages the earlier one missed and fetched all of them. Rule recorded: keep every job's fetch list.
- 2026-11-29 - A quotation check ran from an inline script that was not saved, so whether one spliced quotation was among those it tested cannot be shown. Rule: save the check script and its ledger with the fetched pages.

## Related

[INC-0699](./INC-0699-a-review-log-sentence-made-an-author-s-separate-comparison-s.md) [INC-0381](./INC-0381-a-whole-tree-content-digest-detected-a-dependency-change-but.md) [INC-0510](./INC-0510-mutation-restore-receipts-were-kept-only-in-tool-output-so-t.md)
