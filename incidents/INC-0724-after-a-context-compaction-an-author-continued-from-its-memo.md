---
id: INC-0724
title: After a context compaction an author continued from its memory of the done criteria while the brief lay on disk
date: 2026-11-29
classes: [false-green]
severity: low
status: open
topic: false-green/oracle-or-claim-written-from-memory
occurrences: 1
---

# INC-0724 - After a context compaction an author continued from its memory of the done criteria while the brief lay on disk

**Catalog:** [root](../catalog/README.md) / [false-green](../catalog/false-green/README.md) / [A test oracle, locator or review claim came from memory, not source](../catalog/false-green/oracle-or-claim-written-from-memory.md)

**Cost:** Not stated in the input: a cost. The author reported it itself, in the report file its final message pointed to.

## Signature - how you recognise it

Work continues after a context compaction against remembered done criteria, while the brief that states them sits on disk unopened.

## What happened

An author of a document revision worked from its own memory of the job's done criteria after a context compaction, although the brief that states them was on disk. The author reported this itself, in the report file its final message pointed to, and the lead read that file in full. The input does not say whether the remembered criteria differed from the brief's.

## Root cause

After the compaction the author worked from its memory of the done criteria, not from the brief on disk.

## Why it was hard to see

The input does not say what made the gap visible beyond the author's own report of it, or why the memory was trusted.

## Fix

Rule recorded: after a compaction, re-read the brief from disk before continuing. The input does not say whether the brief was reopened in this run.

## Verification

Checked: the author reported it in the report file its final message named, and the lead read that file in full. Not stated in the input: whether the brief was re-read, or whether the remembered criteria differed from the brief's.

## Transferable rule

> After a context compaction, reopen the brief and its done criteria from disk before continuing the job; a remembered criterion is not the criterion.

## Related

[INC-0503](./INC-0503-a-brief-stated-a-baseline-environment-from-a-compacted-summa.md) [INC-0449](./INC-0449-the-lead-missed-six-teammate-replies-across-a-context-compac.md)
