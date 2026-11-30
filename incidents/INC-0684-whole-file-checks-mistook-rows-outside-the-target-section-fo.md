---
id: INC-0684
title: Whole-file checks mistook rows outside the target section for evidence
date: 2026-11-27
classes: [detector-fail-closed, false-green, tooling-paths]
severity: medium
status: mitigated
topic: null
occurrences: 10
---

# INC-0684 - Whole-file checks mistook rows outside the target section for evidence

**Catalog:** [root](../catalog/README.md) / [detector-fail-closed](../catalog/detector-fail-closed/README.md)

**Cost:** Three checks stopped, one tally overstated a table by one row, and an author reshaped an unrelated table to satisfy a checker. No elapsed time was reported.

## Signature - how you recognise it

A check intended for one table parses or counts the whole document; a legend or a second table matches the same pattern.

## What happened

Seen four times: an update assertion rejected a phrase also used in a legend; an audit parser read a summary table with the same identifiers and failed its duplicate-key check; a dependency checker crashed after treating log rows as work items; and a whole-file phrase count gave thirteen rows for a twelve-row table because an older section supplied a match. The dependency checker repeated the same error already found in the audit parser.

## Root cause

Text resemblance was treated as proof of membership in the target section. The match ran before the document was sliced to the relevant heading or table.

## Why it was hard to see

A checker looks correct on documents where only one section has that row shape. A second table can reuse the same identifiers legitimately and change the result without changing the target table at all.

## Fix

Isolate the named section, then match its entry rows rather than phrases anywhere in the file. Exercise the checker with a matching row outside the section and inspect sibling checkers after finding this defect.

## Verification

The legend, duplicate-key assertion, log table, and independent row tally located the unwanted matches. No regression with matching out-of-section rows was reported.

## Transferable rule

> Bound each parser, assertion, or count to its intended section before matching entries; test that an identical row elsewhere has no effect, and inspect sibling checks for the same fault when it is found.

## Recurrences

Occurrences: 10. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A brief generator checked a whole review for model names even though the reviewer model appears in its first line. The assertion was moved to the replacement texts consumed by the brief.
- 2026-11-29 - A brief generator used a fixed character window as a section boundary and found one false hit in the next section. Reading the output and markup caught it; the generator now uses the page headings as boundaries.
- 2026-11-29 - A check meant for added log lines scanned the whole file. An older entry quoted a matching pattern, so the assertion stopped the script before it wrote anything.
- 2026-11-29 - A check required a status word on every line citing a page instead of only where the feature was credited. The lead read the failure before reporting anything; the final checks passed.
- 2026-11-29 - A check that counted a corrected quotation anywhere in the file failed, because the only line still holding it is the new log row that records the words removed, which the lead's own ruling requires to be there.
- 2026-11-29 - A dry-run lookup searched a whole log for a row id also used in an earlier table. Rule restated: look a row up inside its own table.
- 2026-11-29 - A review-brief generator used a phrase that matched the document body and a quotation in its review log. The uniqueness assertion stopped the script before it wrote anything; the anchor was then restricted to the start of a line.
- 2026-11-29 - A whole-file check keyed rows by number, so another table with the same numbers overwrote the target rows in the check. Comparing the assertion with the file showed that the reported change had not occurred.
- 2026-11-29 - In an authoring run, a log row first wrote the bracketed blocking tag in prose, which would have raised the count of labels in the file from one to two. The input lists a done-check on the label count among the author's checks. Rule here: never write a counted tag in log prose.

## Related

[INC-0642](./INC-0642-a-quote-check-passed-on-the-collector-s-own-annotations-beca.md) [INC-0070](./INC-0070-two-reviewers-table-parsers-undercounted-rows-on-escaped-pip.md) [INC-0118](./INC-0118-a-reason-regex-matched-text-the-test-itself-injected-and-mis.md)
