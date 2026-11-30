---
id: INC-0737
title: A log entry stated an untested cause as fact
date: 2026-11-29
classes: [spec-and-scope]
severity: low
status: mitigated
topic: spec-and-scope/records-drift-or-lose-provenance
occurrences: 1
---

# INC-0737 - A log entry stated an untested cause as fact

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [A cited baseline, count, line, or digest no longer matches its source](../catalog/spec-and-scope/records-drift-or-lose-provenance.md)

**Cost:** One clause of a log entry was found not established when the lead re-read the entry before it was curated; a later entry and the curation brief carry the correction. Not stated in the input: the time spent, or whether the earlier entry itself was reworded.

## Signature - how you recognise it

A log entry states a cause, and the writer's own check output shows only a narrower fact.

## What happened

A lead's log entry said that the nested pages of a section were not linked from the page the author started from. What had been checked was only that the nested pages are not among the links on the section's index page; where the author started is not known. The lead found this by re-reading the entry against its own check output before the entry was curated, logged a correction, and the curation brief for that entry carries the correction.

## Root cause

The entry stated as the cause a clause that had not been tested. The check covered the links on the section's index page; it did not establish where the author started. Not stated in the input: why the clause was written as established.

## Why it was hard to see

Not stated in the input: why the clause read as established when it was written. What the input gives is the distance between the two statements: that the nested pages are not among the links on the section's index page was checked, and where the author started was not.

## Fix

The lead logged the correction, and the curation brief for the earlier entry carries it. Rule recorded: a log entry states what was checked, and a cause that was not tested is written as not established, not as the cause. Not stated in the input: whether the earlier entry itself was reworded.

## Verification

Checked: the lead re-read the entry against its own check output before the entry was curated, and the curation brief for that entry carries the correction. Not stated in the input: where the author started, whether the earlier entry was reworded, or whether the rule held in later entries.

## Transferable rule

> In a log entry, state what was checked; write a cause that was not tested as not established, never as the cause.

## Related

[INC-0718](./INC-0718-a-search-behind-an-absence-statement-covered-fewer-pages-of.md) [INC-0706](./INC-0706-a-lead-logged-a-reviewer-s-fault-on-an-author-s-word-without.md) [INC-0692](./INC-0692-a-rewrite-of-private-notes-into-generic-records-added-five-d.md) [INC-0699](./INC-0699-a-review-log-sentence-made-an-author-s-separate-comparison-s.md) [INC-0732](./INC-0732-a-lead-relayed-an-unverified-count-discrepancy-before-openin.md)
