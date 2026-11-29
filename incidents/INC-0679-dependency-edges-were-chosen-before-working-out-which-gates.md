---
id: INC-0679
title: Dependency edges were chosen before working out which gates each would spread, and one spread a gate to most of three milestones
date: 2026-11-29
classes: [spec-and-scope]
severity: low
status: mitigated
topic: spec-and-scope/missing-or-late-prerequisites
occurrences: 1
---

# INC-0679 - Dependency edges were chosen before working out which gates each would spread, and one spread a gate to most of three milestones

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [A planned step cannot run because its prerequisite is missing](../catalog/spec-and-scope/missing-or-late-prerequisites.md)

**Cost:** A comparison with the previous plan showed that one added edge made most work in three milestones depend on the same gate. No actual schedule delay was reported.

## Signature - how you recognise it

After a plan revision adds dependency edges, a milestone-by-milestone comparison with the previous version shows many more rows waiting on one gate.

## What happened

The author chose new dependency edges before computing which downstream work would inherit their gates. A comparison with the prior plan showed that one edge extended a gate to most work in three milestones. The follow-up rule was to compute downstream effects before choosing an edge and compare alternatives.

## Root cause

The author did not calculate which downstream items would inherit each gate until after choosing the edges.

## Why it was hard to see

Each edge is small and locally correct; the gate it carries reaches distant rows only through the transitive closure of the graph, which no single row shows.

## Fix

For each candidate edge, compute which gates reach which rows and milestones before choosing it, compare the alternatives on that spread, and diff each milestone's gate set against the previous version.

## Verification

The lead's gate comparison against the previous version showed the spread. Not checked in the input: which edge was finally adopted, or its final spread.

## Transferable rule

> Before choosing a dependency edge, compare the gates each candidate would add to downstream rows and milestones against the current graph, considering only candidates that satisfy the prerequisite.

## Related

[INC-0304](./INC-0304-a-test-was-about-to-move-to-satisfy-a-dependency-without-rea.md)
