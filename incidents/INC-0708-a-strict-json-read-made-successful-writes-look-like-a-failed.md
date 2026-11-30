---
id: INC-0708
title: A strict JSON read made successful writes look like a failed operation
date: 2026-11-29
classes: [tooling-paths, observability]
severity: low
status: open
topic: tooling-paths/chain-ran-on-after-failure
occurrences: 1
---

# INC-0708 - A strict JSON read made successful writes look like a failed operation

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [A shell chain ran on after a failed step, or a refusal sank safe steps](../catalog/tooling-paths/chain-ran-on-after-failure.md)

**Cost:** The listing parse failed; all three writes had already succeeded. The input does not say how much time was spent.

## Signature - how you recognise it

Three write IDs appear before a JSON traceback from the listing that follows them.

## What happened

A listing was piped to a strict JSON parser in the same command as three earlier bookkeeping writes. The parser raised even though the writes had succeeded.

## Root cause

The listing included trailing text after the JSON, and its strict decoder was chained after the writes.

## Why it was hard to see

The parse error followed the write receipts in the same output, obscuring that the writes had succeeded.

## Fix

Run the listing independently of the writes. Check the listing format first or use a parser that accepts its trailing text.

## Verification

Saved output showed three write IDs before the listing-only traceback. The input does not say whether a separate listing or a different parser was tested.

## Transferable rule

> Run a brittle read separately from writes; check the listing format before strict parsing, or use a parser that accepts its trailing text.

## Related

[INC-0050](./INC-0050-bundling-safe-local-steps-with-an-approval-gated-step-loses.md) [INC-0357](./INC-0357-a-landing-helper-piped-a-guarded-commit-into-a-formatter-so.md)
