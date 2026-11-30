---
id: INC-0254
title: Raw evidence was deleted with the scratch area
date: 2026-11-01
classes: [observability, checkpoint]
severity: medium
status: fixed
topic: observability/missing-or-unverifiable-receipts
occurrences: 3
---

# INC-0254 - Raw evidence was deleted with the scratch area

**Catalog:** [root](../catalog/README.md) / [observability](../catalog/observability/README.md) / [Missing evidence keeps findings unverified](../catalog/observability/missing-or-unverifiable-receipts.md)

**Cost:** Minor: caught before it shipped.

## Signature - how you recognise it

Only extracted tables survived.

## What happened

A negative-proof runner deleted its scratch area with the raw evidence JSON inside it.

## Root cause

A negative-proof runner deleted its scratch area with the raw evidence JSON inside it.

## Why it was hard to see

Cleanup is the last step and the evidence was in its path.

## Fix

Copy evidence and logs out before cleanup

## Verification

Checked by the person who reported it. Not checked: whether the new rule prevents recurrence.

## Transferable rule

> Copy raw evidence and logs out of a scratch area before the cleanup runs

## Recurrences

Occurrences: 3. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-27 - A document author's check scripts were deleted with the scratch folder and could not be rerun. The author disclosed an edit made after the last run, and the lead ran its own checks on the final file. Keep the check scripts until acceptance.
- 2026-11-29 - An author asked for approval to delete its report file and its scratch folder, holding the fetch logs, fetched pages, edit script and check output, before the lead had verified the job. The lead read the report from the file, copied both, and refused; the author did not retry.

## Related

[INC-0258](./INC-0258-a-failed-closing-run-could-leave-a-signed-record-public.md) [INC-0357](./INC-0357-a-landing-helper-piped-a-guarded-commit-into-a-formatter-so.md) [INC-0360](./INC-0360-ownership-registered-before-a-create-made-a-definite-duplica.md) [INC-0468](./INC-0468-a-helper-finished-its-work-but-hung-in-the-framework-shutdow.md)
