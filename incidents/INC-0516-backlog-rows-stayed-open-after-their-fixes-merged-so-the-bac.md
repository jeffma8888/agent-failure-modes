---
id: INC-0516
title: Backlog rows stayed open after their fixes merged, so the backlog no longer showed what was done
date: 2026-11-02
classes: [checkpoint]
severity: low
status: mitigated
topic: null
occurrences: 3
---

# INC-0516 - Backlog rows stayed open after their fixes merged, so the backlog no longer showed what was done

**Catalog:** [root](../catalog/README.md) / [checkpoint](../catalog/checkpoint/README.md)

**Cost:** Six rows needed a catch-up status update, with a backlog check that must pass.

## Signature - how you recognise it

The backlog lists as open rows whose fixes are already on the main line.

## What happened

Six backlog rows whose fixes had already merged were still open. A plan update was assigned to set each status with its merge commit, and the backlog check must pass. The backlog is the record of what is done, and it stops being that record when merged work is not marked.

## Root cause

Marking a row done was a separate step from the merge, with no check tying the two together.

## Why it was hard to see

Each open row looks like pending work, so the staleness is visible only to someone comparing the backlog with the history.

## Fix

Update a row status with the merge commit when its fix merges, and run the backlog check.

## Verification

Checked by the person who reported it. Not checked: whether the new rule prevents recurrence.

## Transferable rule

> Update a backlog row status with the merge commit at the time its fix merges, so the backlog stays the record of what is done.

## Recurrences

Occurrences: 3. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-26 - An approval was already in the review log, but the document header still called the same revision a draft. A later reviewer noticed the split; update the visible status in the same change that records approval.
- 2026-11-29 - For four days a folder index showed outdated statuses for two documents: status had been changed in each document and never in the index. A third-round reviewer found it. Keep one status source, or update every copy in the same change and compare the copies by script.

## Related

[INC-0449](./INC-0449-the-lead-missed-six-teammate-replies-across-a-context-compac.md)
