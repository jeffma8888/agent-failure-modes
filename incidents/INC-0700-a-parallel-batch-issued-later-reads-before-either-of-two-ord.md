---
id: INC-0700
title: A parallel batch issued later reads before either of two ordered briefs could govern them
date: 2026-11-27
classes: [concurrency, spec-and-scope]
severity: low
status: open
topic: null
occurrences: 3
---

# INC-0700 - A parallel batch issued later reads before either of two ordered briefs could govern them

**Catalog:** [root](../catalog/README.md) / [concurrency](../catalog/concurrency/README.md)

**Cost:** Two briefs and later reads went out in one batch instead of the prescribed order; no resulting bad read or rework was reported.

## Signature - how you recognise it

A call reads an overriding brief in the same parallel block as actions the brief is supposed to govern.

## What happened

A curator read two briefs, one of which overrides the other. The curator issued both reads in parallel with later reads, rather than reading the briefs in their stated order before acting.

## Root cause

The later reads went out in the same block that retrieved the instructions governing them.

## Why it was hard to see

Reading files looks like independent work even when one file determines which other reads should be made.

## Fix

The curator reported the ordering slip and recorded that the governing brief must be read before acting on the briefs.

## Verification

Checked: the curator reported the parallel block and stated order. Not reported: any incorrect read resulting from the slip or a later run using separate blocks.

## Transferable rule

> Read briefs in the required order, resolve any overriding instructions before acting on either brief, and issue governed reads in a later block.

## Recurrences

Occurrences: 3. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A curator read ordered briefs in parallel, so one could not inform the next. The input reports a draft-to-source re-read for the run, but does not say how the ordering slip was noticed or report an incorrect read that followed.
- 2026-11-29 - In a curator's run, the call that created the output file shared a block with a read of the brief. Not stated in the input: which check showed it, or any consequence.

## Related

[INC-0048](./INC-0048-citing-an-identifier-in-the-same-parallel-tool-block-that-cr.md) [INC-0634](./INC-0634-a-record-naming-a-commit-id-was-written-in-the-same-parallel.md)
