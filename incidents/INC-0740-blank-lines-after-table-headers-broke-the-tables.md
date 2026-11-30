---
id: INC-0740
title: Blank lines after table headers broke the tables
date: 2026-11-29
classes: [tooling-paths]
severity: low
status: mitigated
topic: tooling-paths/valid-alone-fails-in-host
occurrences: 1
---

# INC-0740 - Blank lines after table headers broke the tables

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [Code valid alone fails in the host runtime, module form or generator](../catalog/tooling-paths/valid-alone-fails-in-host.md)

**Cost:** One cross-review output file was rewritten in full. Not stated in the input: the time spent.

## Signature - how you recognise it

A file created from a template has a blank line after each table header, and its tables are broken.

## What happened

In a cross-review, a curator first created its output file from a template, with a blank line after each table header, which breaks the tables. The file was rewritten in full. The input lists reopening the file among the curator's own checks.

## Root cause

The file as first created had a blank line after each table header, which breaks the tables. Not stated in the input: whether the blank lines were in the template or were added when the file was created from it.

## Why it was hard to see

Not stated in the input: how the broken tables showed. The input lists reopening the file among the curator's own checks.

## Fix

The file was rewritten in full. Rule recorded: check a table after writing it.

## Verification

The input lists reopening the file among the curator's own checks and says the file was rewritten in full. Not stated in the input: how the rewritten tables were checked or whether the template changed.

## Transferable rule

> Check each table after writing it: leave no blank line after its header.

## Related

[INC-0250](./INC-0250-bare-angle-bracket-slots-turned-a-markdown-note-into-raw-tex.md)
