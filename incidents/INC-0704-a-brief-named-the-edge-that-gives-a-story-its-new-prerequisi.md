---
id: INC-0704
title: A brief named the edge that gives a story its new prerequisite from reading the table, without querying the dependency graph, and the path was wrong
date: 2026-11-29
classes: [spec-and-scope, delegation]
severity: low
status: mitigated
topic: spec-and-scope/claims-outrun-available-evidence
occurrences: 1
---

# INC-0704 - A brief named the edge that gives a story its new prerequisite from reading the table, without querying the dependency graph, and the path was wrong

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [Claims or instructions say more than the evidence supports](../catalog/spec-and-scope/claims-outrun-available-evidence.md)

**Cost:** A brief gave the author a wrong path, which the author's closure comparison corrected. The input does not state a time cost.

## Signature - how you recognise it

A brief or note states the edge or path by which an item reaches a prerequisite, and no query of the dependency graph is behind the statement.

## What happened

A lead's brief told the author which edge gives a downstream story its new prerequisite. The lead wrote that path from reading the table and did not query the dependency graph. The path was wrong: the story gains the prerequisite through two other stories. The author's own closure comparison corrected it, and the lead's script confirmed the correction.

## Root cause

The path was written from reading the table instead of from a query on the dependency graph.

## Why it was hard to see

The lead's sweep checked that the prerequisite is reached, not through what; the story does gain it, but through two other stories.

## Fix

Rule adopted: a statement about a path in a dependency graph comes from a query on the graph, not from reading rows. Here the author's closure comparison corrected the path and the lead's script confirmed it.

## Verification

Checked: the author's closure comparison corrected the path, and the lead's script confirmed it. Not stated in the input: whether the brief was reissued with the corrected path.

## Transferable rule

> Take every statement about a path in a dependency graph, such as which edge or stories carry a prerequisite, from a query on the graph, not from reading rows; a check that the prerequisite is reached does not show through what.

## Related

[INC-0679](./INC-0679-dependency-edges-were-chosen-before-working-out-which-gates.md) [INC-0683](./INC-0683-a-prerequisite-audit-reported-a-pass-after-checking-for-any.md) [INC-0713](./INC-0713-document-figures-were-written-without-computing-them-from-th.md)
