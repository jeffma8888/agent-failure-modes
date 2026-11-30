---
id: INC-0252
title: A word grep reported a failure in a passing log
date: 2026-11-01
classes: [false-green, observability]
severity: medium
status: fixed
topic: false-green/count-or-total-computed-wrong
occurrences: 2
---

# INC-0252 - A word grep reported a failure in a passing log

**Catalog:** [root](../catalog/README.md) / [false-green](../catalog/false-green/README.md) / [A reported count, total or ledger does not match what ran](../catalog/false-green/count-or-total-computed-wrong.md)

**Cost:** Minor: caught before it shipped.

## Signature - how you recognise it

A test title contained the word.

## What happened

A word grep for failed over a passing log matched a passing test title.

## Root cause

A word grep for failed over a passing log matched a passing test title.

## Why it was hard to see

The word appears in names as well as in results.

## Fix

Count failures from the runner summary lines

## Verification

Checked by the person who reported it. Not checked: whether the new rule prevents recurrence.

## Transferable rule

> Count failures from runner summary lines, never from a word match

## Recurrences

Occurrences: 2. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A check tally counted 15 occurrences of the success word for 14 questions because another output line also contained it. The mismatch with the number of questions exposed the overcount. Count only the checker's result lines.

## Related

[INC-0182](./INC-0182-a-marker-generator-covered-every-payload-of-a-root-when-only.md) [INC-0464](./INC-0464-color-escape-codes-in-a-report-broke-an-extraction-assertion.md)
