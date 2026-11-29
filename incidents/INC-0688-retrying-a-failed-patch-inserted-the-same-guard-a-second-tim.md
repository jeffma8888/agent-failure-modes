---
id: INC-0688
title: Retrying a failed patch inserted the same guard a second time
date: 2026-11-29
classes: [tooling-paths, false-green]
severity: low
status: mitigated
topic: tooling-paths/edit-or-match-hit-wrong-bytes
occurrences: 1
---

# INC-0688 - Retrying a failed patch inserted the same guard a second time

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [An edit anchor or text match hit different bytes than you meant](../catalog/tooling-paths/edit-or-match-hit-wrong-bytes.md)

**Cost:** The target ended up with one redundant guard. No behavioral impact or elapsed time was reported.

## Signature - how you recognise it

A patch reports an error; the same change is retried, and inspection finds two copies of the insertion on disk.

## What happened

A patch script raised an error after it had written to the target. Its operator assumed the error meant no write had occurred and retried the insertion. The retry added a second copy of a guard already present from the failed call.

## Root cause

The error was interpreted as a rollback receipt, although the script could stop after persisting a side effect and the patch was not safe to repeat.

## Why it was hard to see

The same failure status can occur before or after a write. A retry can then appear to succeed without revealing that it applied the change twice.

## Fix

Inspect the file or diff immediately after the error, compare the actual state with the intended change, and apply only missing edits. Make simple insertions prove that the desired text appears exactly once.

## Verification

The source does not say how the second copy was found. No replay of a patch that fails after writing was reported, so the read-before-retry rule is untested.

## Transferable rule

> Read the current target and diff after a failed patch before retrying; reconcile any writes already made and verify the completed change appears exactly once.

## Related

[INC-0051](./INC-0051-a-fallible-edit-script-followed-by-a-semicolon-let-the-commi.md) [INC-0043](./INC-0043-an-anchored-replace-that-matches-a-prefix-of-a-line-is-still.md)
