---
id: INC-0728
title: A page title quoted in a table cell carried the column separator and split the table row into five cells
date: 2026-11-29
classes: [tooling-paths, detector-fail-open]
severity: low
status: open
topic: tooling-paths/edit-or-match-hit-wrong-bytes
occurrences: 1
---

# INC-0728 - A page title quoted in a table cell carried the column separator and split the table row into five cells

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [An edit anchor or text match hit different bytes than you meant](../catalog/tooling-paths/edit-or-match-hit-wrong-bytes.md)

**Cost:** Not stated in the input: a cost. The malformed row was found by the lead's structural check of cells.

## Signature - how you recognise it

A table row holds more cells than the table has columns, and the extra separator comes from a quoted page title inside one cell.

## What happened

An author quoted a page title in a table cell. The title contains the table's column separator, so the table row split into five cells. The author's verifier did not count cells, and the lead's structural check of cells found it.

## Root cause

A quoted title containing the table's column separator was written into a cell as it stood, and no check of the author's counted the cells of the table row after the edit.

## Why it was hard to see

Not stated in the input: why the separator in the quoted title went unnoticed. The author's verifier did not count cells.

## Fix

Rule recorded: count the cells of every table row after an edit, and give a quoted title without the separator. The input does not say whether the cell was rewritten.

## Verification

Checked: the lead's structural check counted the cells of the table row. Not stated in the input: whether the quoted title was rewritten, or whether the other rows of the table were counted.

## Transferable rule

> After every edit to a table, count the cells of each row against its header, and write a quoted title without the table's column separator.

## Related

[INC-0070](./INC-0070-two-reviewers-table-parsers-undercounted-rows-on-escaped-pip.md) [INC-0684](./INC-0684-whole-file-checks-mistook-rows-outside-the-target-section-fo.md)
