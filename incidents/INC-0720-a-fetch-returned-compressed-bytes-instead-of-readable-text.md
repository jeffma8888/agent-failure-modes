---
id: INC-0720
title: A fetch returned compressed bytes instead of readable text
date: 2026-11-29
classes: [tooling-paths]
severity: low
status: open
topic: tooling-paths/tool-defaults-not-target
occurrences: 1
---

# INC-0720 - A fetch returned compressed bytes instead of readable text

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [The tool's own resolution or defaults, not the target, caused it](../catalog/tooling-paths/tool-defaults-not-target.md)

**Cost:** One fetch in each of two runs returned compressed bytes; in the first run no edit used them. Not stated in the input: time cost, or whether the output of the second fetch was used.

## Signature - how you recognise it

A fetch returns compressed bytes rather than readable output.

## What happened

In an authoring run, one fetch returned compressed bytes. The issue was noticed before any edit used the result. In another authoring run, one fetch made without the decompression option returned compressed bytes.

## Root cause

The first fetch returned compressed bytes; the input does not say how it was requested. The second fetch was made without the decompression option.

## Why it was hard to see

Not stated in the input: why the first fetch returned compressed bytes, or why the decompression option was left out of the second fetch.

## Fix

Request decompression on the fetch.

## Verification

The input lists empty or unreadable output among the author's own checks in the first run and says the slip was caught before any edit used the result. For the second run it lists the commands' own output among self-reported checks, recorded from the lead's notes of a final message that was not re-read. Not stated in the input: whether either fetch was retried with decompression.

## Transferable rule

> Request decompression on every fetch.
