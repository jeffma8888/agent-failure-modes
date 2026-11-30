---
id: INC-0712
title: Import-based validation left bytecode in a shared scratch folder
date: 2026-11-29
classes: [tooling-paths]
severity: low
status: open
topic: tooling-paths/tool-defaults-not-target
occurrences: 1
---

# INC-0712 - Import-based validation left bytecode in a shared scratch folder

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [The tool's own resolution or defaults, not the target, caused it](../catalog/tooling-paths/tool-defaults-not-target.md)

**Cost:** Bytecode was found again in a shared scratch folder. The input does not say how many files there were or how much time cleanup took.

## Signature - how you recognise it

A shared scratch folder contains bytecode from import-based validation, with no single writer identified as its source.

## What happened

During a corpus merge, a curator's folder listing showed bytecode again. It came from import-based validation runs and could not be attributed to one writer.

## Root cause

The validator imported modules and those runs wrote bytecode.

## Why it was hard to see

The files could not be attributed to one writer.

## Fix

Set the no-bytecode option inside the validator rather than depending on a flag supplied by each caller.

## Verification

A folder listing showed the bytecode. The input does not say who wrote it or whether validation was rerun with the setting enabled internally.

## Transferable rule

> Disable bytecode generation in an import-based validator before it imports the files it checks; do not depend on every caller setting a flag.
