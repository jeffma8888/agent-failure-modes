---
id: INC-0680
title: Re-checks of a plan revision could not see removed conditions: one listed cells that got shorter, one checked only added text
date: 2026-11-27
classes: [spec-and-scope, false-green]
severity: medium
status: mitigated
topic: spec-and-scope/records-drift-or-lose-provenance
occurrences: 1
---

# INC-0680 - Re-checks of a plan revision could not see removed conditions: one listed cells that got shorter, one checked only added text

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [A cited baseline, count, line, or digest no longer matches its source](../catalog/spec-and-scope/records-drift-or-lose-provenance.md)

**Cost:** The length-based check missed one lost condition, and three dropped or narrowed qualifiers passed re-verification before the author's deletion diff found them.

## Signature - how you recognise it

A revision is verified by a proxy (which cells got shorter, whether the added text is sourced), and a condition the source requires is missing from a line that grew or was rewritten.

## What happened

Two checks of plan revisions failed to detect lost conditions. A re-verification brief prescribed listing the acceptance cells that got shorter, but the one lost condition sat in a cell that got longer; the reviewer found it by comparing each changed clause with its source requirement, beyond what the brief asked. Separately, the author had checked its revision for added text against the sources but never compared old with new for removed words. Run for the first time, that comparison found three qualifiers dropped or narrowed (a clean host, no audit event lost narrowed to the last audit event, a distinct reviewer), all three of which the reviewer's re-verification had passed. Neither check measured what wording had been removed.

## Root cause

A loss was looked for with signals that do not measure loss: a rewritten line can grow while dropping a qualifier, and checking that new words are sourced says nothing about the words that went away.

## Why it was hard to see

A rewrite can add sourced text while dropping a condition, so neither line length nor checking additions can show that all prior conditions survived.

## Fix

After every revision, diff old against new for removed words in every acceptance line and exit test, check each removal and each changed clause against the requirement it traces to, and restore any qualifier the source states.

## Verification

Checked: comparing old and new wording exposed three missing or narrowed qualifiers; the full record-population wording was restored. Not checked: restoration of the other two qualifiers or coverage outside the changed acceptance lines.

## Transferable rule

> After any revision, diff old against new for removed words in every acceptance line and exit test, and compare each changed clause with the source requirement it traces to; neither a change in length nor a check that added text is sourced shows that a condition survived.

## Related

[INC-0358](./INC-0358-a-restated-rule-gained-a-qualifier-the-original-ruling-never.md) [INC-0302](./INC-0302-a-plan-revision-left-stale-operative-text-that-only-an-indep.md)
