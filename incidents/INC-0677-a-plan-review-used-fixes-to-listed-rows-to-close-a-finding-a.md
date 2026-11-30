---
id: INC-0677
title: A plan review used fixes to listed rows to close a finding about every row
date: 2026-11-27
classes: [spec-and-scope, false-green]
severity: medium
status: mitigated
topic: spec-and-scope/fix-misses-related-consumers
occurrences: 3
---

# INC-0677 - A plan review used fixes to listed rows to close a finding about every row

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [A local fix leaves sibling cases or callers broken](../catalog/spec-and-scope/fix-misses-related-consumers.md)

**Cost:** The same finding drew three REVISE verdicts: the reviews identified eleven, then two, then eight instances. A keyword probe after the third still returned candidates.

## Signature - how you recognise it

A finding about every row is treated as closed once the listed cases are fixed, but later reviews name more cases.

## What happened

A plan review required each work item to reach its prerequisites. The finding was treated as closed once the listed cases were fixed. Three reviews reported eleven, two and eight instances respectively, and a keyword probe across the plan still returned candidates after the third. The follow-up rule called for a complete per-item table under a stated test, with the reviewer ruling on the table.

## Root cause

The listed instances were used as the scope of closure even though the finding applied to every row.

## Why it was hard to see

A checklist of the named fixes can be complete while leaving unlisted rows unchecked.

## Fix

Restate the finding as a property with an explicit test, produce a table with one line per row giving that test's result, and have the reviewer rule on the whole table rather than on the instances it first listed.

## Verification

Checked: the reviews surfaced more instances, and the keyword probe still returned candidates after the third review. Not checked: whether a completed per-row table established closure.

## Transferable rule

> When a finding is quantified over every row, close it only on a complete per-row table produced under a written test, and have the reviewer rule on that table; the instances a review lists are samples of the scope, never the scope.

## Recurrences

Occurrences: 3. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A lead simulated a reviewer's repairs (bytes, structure, gates) before sending them: that proved the text applies cleanly, not that the list was complete, and the property stated of every row was not run over the whole table. One more row was missing; a ten-line script over the table finds it.
- 2026-11-29 - A redirect audit first took the reviewer's list as exhaustive. A sweep of every source address found five more moved sources with no note on their source line. The listed examples did not delimit the audit.

## Related

[INC-0255](./INC-0255-one-batch-finding-hid-45-files-with-the-same-dependency.md) [INC-0535](./INC-0535-a-standing-promise-to-guard-every-proven-behavior-had-no-inv.md) [INC-0499](./INC-0499-the-first-defect-of-a-kind-prompted-an-audit-of-the-whole-ki.md)
