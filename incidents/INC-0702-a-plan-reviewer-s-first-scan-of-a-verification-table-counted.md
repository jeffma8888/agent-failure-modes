---
id: INC-0702
title: A plan reviewer's first scan of a verification table counted only ids typed out in a cell and missed a range of ids and three steps named by description
date: 2026-11-29
classes: [detector-fail-open, spec-and-scope]
severity: low
status: open
topic: detector-fail-open/wrong-parser-or-pattern
occurrences: 1
---

# INC-0702 - A plan reviewer's first scan of a verification table counted only ids typed out in a cell and missed a range of ids and three steps named by description

**Catalog:** [root](../catalog/README.md) / [detector-fail-open](../catalog/detector-fail-open/README.md) / [A parser or pattern reads the wrong evidence](../catalog/detector-fail-open/wrong-parser-or-pattern.md)

**Cost:** The first scan missed a range of ids and three steps named by description. The input does not state a time cost.

## Signature - how you recognise it

A scan of an assignment table counts only ids spelled out in its cells, while a cell gives a range of ids or names a step by description.

## What happened

A plan reviewer's first scan of a verification table counted only ids typed out in a cell, and missed a range of ids and three steps named by description. The lead asked for one ruling over the whole table before the next revision; reconciling all three of the table's columns with the milestone exit tests exposed the miss.

## Root cause

The scan matched only ids typed out in a cell, so items given as a range of ids or as steps named by description were missed.

## Why it was hard to see

Some items appear in the table as a range of ids or as steps named by description, not as typed-out ids. Not stated in the input: why the scan counted only typed-out ids.

## Fix

Rule adopted: expand ranges of ids and steps named by description into ids before classifying.

## Verification

Checked: reconciling all three columns with the milestone exit tests exposed the items the first scan missed. Not stated in the input: whether the scan was rerun with the ranges and the named steps expanded, or the outcome of the whole-table ruling.

## Transferable rule

> Expand every range of ids and every step named by description into ids before classifying the items of a table; a scan that counts only ids typed out in a cell misses the rest.

## Related

[INC-0678](./INC-0678-a-per-row-prerequisite-sweep-read-acceptance-cells-and-exit.md) [INC-0029](./INC-0029-when-a-check-reports-missing-content-the-extractor-is-the-fi.md)
