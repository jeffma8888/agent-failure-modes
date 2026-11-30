---
id: INC-0296
title: Plan line anchors drifted with each plan version
date: 2026-11-01
classes: [spec-and-scope, stale-module]
severity: medium
status: fixed
topic: spec-and-scope/records-drift-or-lose-provenance
occurrences: 4
---

# INC-0296 - Plan line anchors drifted with each plan version

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [A cited baseline, count, line, or digest no longer matches its source](../catalog/spec-and-scope/records-drift-or-lose-provenance.md)

**Cost:** Minor: caught before it shipped.

## Signature - how you recognise it

Correct line citations became off by one after a later plan revision.

## What happened

coverage cited plan rows by line number, and a later plan revision shifted the lines while the requirement stayed the same

## Root cause

coverage cited plan rows by line number, and a later plan revision shifted the lines while the requirement stayed the same

## Why it was hard to see

The anchor was right when written, so the drift is nobody's error.

## Fix

Cite the row ID, with section and step where needed; use a line number only with the baseline revision it was read at

## Verification

Checked by the person who reported it. Not checked: whether the new rule prevents recurrence.

## Transferable rule

> Cite plan rows by identity; line drift alone is not a finding

## Recurrences

Occurrences: 4. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A cross-review looked up a source entry by physical line number and got another entry. Matching by the source row ID exposed the error.
- 2026-11-29 - In a cross-review, source entries looked up by physical line number returned other ids, and were reopened by identifier before any verdict. The input lists the ids in the output among the curator's own checks. Rule here: look a log entry up by its id, not by its line number.
- 2026-11-29 - In a curator's revision, a lookup by file line number returned another entry and was redone by id. Not stated in the input: what the corrected lookup returned.

## Related

[INC-0054](./INC-0054-a-display-name-drifted-from-the-model-identifier-it-was-supp.md)
