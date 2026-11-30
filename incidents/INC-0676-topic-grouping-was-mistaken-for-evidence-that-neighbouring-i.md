---
id: INC-0676
title: Topic grouping was mistaken for evidence that neighbouring incidents were repeats
date: 2026-11-19
classes: [spec-and-scope, identity-and-keying]
severity: low
status: mitigated
topic: spec-and-scope/claims-outrun-available-evidence
occurrences: 5
---

# INC-0676 - Topic grouping was mistaken for evidence that neighbouring incidents were repeats

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [Claims or instructions say more than the evidence supports](../catalog/spec-and-scope/claims-outrun-available-evidence.md)

**Cost:** Review and revision cycles before publication; no time estimate was supplied.

## Signature - how you recognise it

A taxonomy pass marks same-topic neighbours as repeats even though their mechanisms or preventing rules differ.

## What happened

Taxonomist agents asked to mark repeats while grouping incidents into topics treated same-topic neighbours as repeated failures. Independent cross-model reviewers rejected the unsupported repeat links; in one group, nine proposed repeats became two. The mistake was caught before publication and required review and revision cycles.

## Root cause

Topic membership was used as a proxy for recurrence identity. A shared subject does not establish the same failure mechanism and the same rule that would prevent it.

## Why it was hard to see

Neighbours share vocabulary and context, so a plausible topic grouping can make a repeat link look justified without the causal comparison that repeat classification requires.

## Fix

Have an independent cross-model reviewer compare each proposed repeat with its canonical on both mechanism and preventing rule, and remove links where either differs. Keep topic grouping separate from recurrence decisions.

## Verification

Reported check: independent cross-model review reduced one group from nine proposed repeats to two and caught the mistake before publication. Not checked here: individual reviewer artifacts or whether the clarified criterion prevents future recurrence.

## Transferable rule

> Mark a repeat only after comparing the candidate and canonical for the same mechanism AND the same preventing rule; topic membership or lexical similarity alone never establishes recurrence.

## Recurrences

Occurrences: 5. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - In a cross-review, a curator compared three modules and found two wrong links in its own: a foreground deadline filed as a clipped read and an uncomputed figure filed as a summary from expectation. Neither canonical rule would have prevented its case.
- 2026-11-29 - In a cross-review, a curator held that a record of its own module should be merged into another module's record after applying the same-rule test in one direction only; run in both directions, its record's rule would not have prevented the other slip. The input names the lead's ruling for the merge.
- 2026-11-29 - Reviewing another module, a curator nearly decided two verdicts on a shared root cause alone, before testing whether the existing record's rule is one the new case's author could have followed. Caught on the curator's own re-reads.
- 2026-11-29 - Two duplicate hints from a lead did not hold when a curator compared cases with the proposed records: a spliced quote was a repeat, and recalled file names fit another record. Rule restated: a lead's hint is a lead, not a ruling; the curator tests it against the target record's rule.

## Provenance

Where this was observed, so the claim is checkable rather than anecdotal:

- https://github.com/jeffma8888/agent-failure-modes/blob/main/AGENTS.md - write protocol step 3 codifies the rule: a repeat needs the same mechanism AND the same preventing rule; "same topic or similar wording is NOT enough".

## Related

[INC-0028](./INC-0028-when-two-distributions-overlap-there-is-no-threshold-change.md) [INC-0185](./INC-0185-rename-detection-reported-a-false-rename-in-a-merge.md) [INC-0306](./INC-0306-a-conditional-diagnosis-was-closed-from-the-actor-s-account.md)
