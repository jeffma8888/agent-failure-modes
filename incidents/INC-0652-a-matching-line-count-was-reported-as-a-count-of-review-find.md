---
id: INC-0652
title: A matching-line count was reported as a count of review findings
date: 2026-11-23
classes: [false-green, tooling-paths]
severity: low
status: fixed
topic: false-green/count-or-total-computed-wrong
occurrences: 6
---

# INC-0652 - A matching-line count was reported as a count of review findings

**Catalog:** [root](../catalog/README.md) / [false-green](../catalog/false-green/README.md) / [A reported count, total or ledger does not match what ran](../catalog/false-green/count-or-total-computed-wrong.md)

**Cost:** The initial report understated nine blocking occurrences as six; a corrected recount resolved it, with no time estimate recorded.

## Signature - how you recognise it

A report labels `rg -c` output as occurrences even though several target matches share a line.

## What happened

The lead reported six blocking findings by using `rg -c`, which counts lines containing a match, not the total number of matches. A second count with `rg -o` piped into `wc -l` found nine occurrences, agreeing with the author count.

## Root cause

The counting command measured a different unit from the one stated in the report, and the count was not cross-checked before communication.

## Why it was hard to see

The command returns a plausible integer without an error. Unless two findings fall on the same line or a second counting method is run, matching lines and matches look equivalent.

## Fix

Use an occurrence-producing command when reporting occurrences, independently recount the result, and label reports with the measured unit.

## Verification

A recount produced nine occurrences versus six matching lines, consistent with the author count. Not checked in the input: whether the corrected method is used on future reports.

## Transferable rule

> When reporting matches, count individual occurrences with `rg -o ... | wc -l`, not matching lines with `rg -c`; state the unit and cross-check the count before a verdict.

## Recurrences

Occurrences: 6. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-27 - An audit counted table rows where its unit was requirement-to-work-item pairs. Flattening the pairs and recounting showed that the first tally answered a different question.
- 2026-11-29 - A brief generator counted bold names as list entries and found three of six. Reading the brief and the page markup caught it before dispatch. The generator now counts the list items.
- 2026-11-29 - A reviewer's first main-content extraction counted one heading once; the raw page shows a second hit, a table-of-contents link and not a second feature. The reviewer reported it among its own learnings.
- 2026-11-29 - A working note gave a count of six, all on one page, where the full listing showed five and one; a count of one label came to 8, 9, 11 or 19 depending on case and on visible text against markup. Rule recorded: state the basis of a count beside it.
- 2026-11-29 - Two checks counted changed places using word-diff fragments, which split one replaced sentence into two or three hits. The failures were read before any defect was reported.

## Related

[INC-0070](./INC-0070-two-reviewers-table-parsers-undercounted-rows-on-escaped-pip.md) [INC-0252](./INC-0252-a-word-grep-reported-a-failure-in-a-passing-log.md)
