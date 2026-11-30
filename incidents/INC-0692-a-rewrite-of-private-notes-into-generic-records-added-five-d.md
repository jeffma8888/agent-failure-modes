---
id: INC-0692
title: A rewrite of private notes into generic records added five details that the source rows do not contain
date: 2026-11-27
classes: [spec-and-scope]
severity: low
status: mitigated
topic: spec-and-scope/claims-outrun-available-evidence
occurrences: 11
---

# INC-0692 - A rewrite of private notes into generic records added five details that the source rows do not contain

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [Claims or instructions say more than the evidence supports](../catalog/spec-and-scope/claims-outrun-available-evidence.md)

**Cost:** Five unsupported details in the first draft of a set of generic records, found and removed on a re-read against the source rows.

## Signature - how you recognise it

A generic record states a detail, for example a consequence, that reads naturally but cannot be pointed to in the row it was written from.

## What happened

A curator rewrote rows of a private log into generic records. The first draft contained five details that were not in the source rows, for example a consequence nobody had stated. The curator re-read each record against its row, found the five, and removed them with edits that assert exactly one match.

## Root cause

The drafted records included factual claims that could not be traced to their source rows.

## Why it was hard to see

A plausible detail can read as part of the source even when the row does not state it; only comparing the factual clauses with that row tests support.

## Fix

Each record was re-read against its source row and the five details were removed with assert-one-match edits. Rule adopted: a rewrite may drop detail but never add it.

## Verification

Checked: the curator re-read each record against its row and removed five details. Not stated in the input: any comparison of the final records with their rows by a second reader.

## Transferable rule

> Compare every factual clause of a generalized record with its source row before validating and remove any claim the row does not state, such as an unstated consequence: a rewrite may drop detail but never add it.

## Recurrences

Occurrences: 11. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A cross-review found clauses the source rows do not state in every one of a curator's ten records (36 finding rows), after the curator's re-read had asked whether each sentence was plausible given its source row, not whether each clause could be pointed to in it. Point to the clause in the source.
- 2026-11-29 - A curator's clause check removed four phrases it had inferred.
- 2026-11-29 - A curator's drafts added details that are not in their sources; the curator found them on its own re-read of each draft against its source before finishing. Rule restated: re-read every drafted sentence against its source.
- 2026-11-29 - A curator's own support pass removed about eight additions that the sources do not state. Rule restated: check each clause against its source before reporting, not after.
- 2026-11-29 - A curator's support pass removed a presupposition about why a fetch returned compressed bytes: its source gives the result and the recommended fix, not the fetch configuration. Rule here: a cause the source does not state is not written as a fact.
- 2026-11-29 - A curator's support pass removed a run name, an actor and two clauses that the source does not state.
- 2026-11-29 - A curator's support pass removed three unsupported clauses, among them words saying that a rule was adopted where the source only records the rule. Rule here: a rule that a source records is recorded, not adopted, unless the source says it was applied.
- 2026-11-29 - Five phrases in two draft log entries were corrected against the reviewer's section before writing. One said a heading was dropped; the source said the extraction counted it once and the raw page showed a second hit.
- 2026-11-29 - In a curation revision, one record had to be reworded because a how-caught cell that lists several checks for several slips does not say which check caught which slip. Self-reported. Rule here: such a cell supports only that the input lists the check.
- 2026-11-29 - The first draft of a curator's review log said a call ended in a traceback where the source says the status was printed next to a traceback; it was rewritten. The input lists re-reading the log against the quoted words among the curator's own checks.

## Related

[INC-0645](./INC-0645-the-agent-taught-its-own-testability-choice-a-query-function.md) [INC-0647](./INC-0647-a-paraphrase-that-added-a-motive-to-a-ruled-out-role-type-ha.md)
