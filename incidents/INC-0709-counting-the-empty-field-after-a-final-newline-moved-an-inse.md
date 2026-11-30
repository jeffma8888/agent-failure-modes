---
id: INC-0709
title: Counting the empty field after a final newline moved an insertion one line late
date: 2026-11-29
classes: [tooling-paths]
severity: low
status: open
topic: tooling-paths/edit-or-match-hit-wrong-bytes
occurrences: 1
---

# INC-0709 - Counting the empty field after a final newline moved an insertion one line late

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [An edit anchor or text match hit different bytes than you meant](../catalog/tooling-paths/edit-or-match-hit-wrong-bytes.md)

**Cost:** An insertion was one line late. The input does not say how much time was spent.

## Signature - how you recognise it

A line scan places an insertion one line after the intended position in a file with a final newline.

## What happened

A review line scan counted an empty field after the file's final newline as a line, so it put an insertion one line late.

## Root cause

The scan treated the empty field following the final newline as a line.

## Why it was hard to see

The input does not say why the extra field was not noticed before the insertion.

## Fix

Split the input into lines while keeping the newline terminators.

## Verification

The check deleted the inserted ranges from bytes with their newlines preserved. The input does not say whether the corrected line scan was rerun.

## Transferable rule

> Split text into lines with the terminators retained; do not count the empty field after a final newline as another line.

## Related

[INC-0713](./INC-0713-document-figures-were-written-without-computing-them-from-th.md)
