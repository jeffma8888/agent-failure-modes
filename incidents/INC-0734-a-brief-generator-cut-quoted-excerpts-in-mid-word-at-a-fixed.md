---
id: INC-0734
title: A brief generator cut quoted excerpts in mid-word at a fixed character count
date: 2026-11-29
classes: [tooling-paths, spec-and-scope]
severity: low
status: open
topic: tooling-paths/edit-or-match-hit-wrong-bytes
occurrences: 1
---

# INC-0734 - A brief generator cut quoted excerpts in mid-word at a fixed character count

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [An edit anchor or text match hit different bytes than you meant](../catalog/tooling-paths/edit-or-match-hit-wrong-bytes.md)

**Cost:** Three quotations in the first generated briefs ended mid-word; the excerpts were reviewed before dispatch.

## Signature - how you recognise it

A generated brief ends several quotations mid-word after slicing them at a character count.

## What happened

The first output from a brief generator shortened three quotations by chopping them at a fixed character count. The input lists proofreading the generated briefs before dispatch among the checks.

## Root cause

The generator cut excerpts at a fixed character count.

## Why it was hard to see

The input does not say why the character cutoff was used.

## Fix

Rule recorded: end a shortened quotation at a clause boundary. The input does not say whether the generator was changed to do this.

## Verification

Checked: the generated briefs were proofread before sending and the input identifies three mid-word cutoffs. Not stated in the input: whether corrected excerpts were regenerated and checked.

## Transferable rule

> When shortening a quotation for a brief, end the excerpt at a clause boundary rather than slicing at a fixed character count.

## Related

[INC-0685](./INC-0685-sentence-punctuation-changed-the-bytes-inside-purportedly-ex.md)
