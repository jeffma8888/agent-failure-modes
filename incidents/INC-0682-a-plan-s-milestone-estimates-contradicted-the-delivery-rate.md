---
id: INC-0682
title: A plan's milestone estimates contradicted the delivery rate the same plan states
date: 2026-11-27
classes: [spec-and-scope]
severity: low
status: fixed
topic: spec-and-scope/requirements-and-limits-collide
occurrences: 1
---

# INC-0682 - A plan's milestone estimates contradicted the delivery rate the same plan states

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [Requirements, units, or hard limits cannot hold together](../catalog/spec-and-scope/requirements-and-limits-collide.md)

**Cost:** Recalculation from story counts exposed an inconsistency between the plan's stated rate and its milestone estimates; no schedule impact was reported.

## Signature - how you recognise it

A milestone's estimate in days differs from its story count divided by the stories-per-day rate stated in the same document.

## What happened

A plan stated a delivery rate in work items per day, but its milestone estimates did not match the work-item counts at that rate. Recalculating the estimates from those inputs exposed the mismatch.

## Root cause

The stated estimates did not enforce the arithmetic relationship between the item counts and the stated delivery rate.

## Why it was hard to see

The inconsistency becomes apparent when the estimate is compared with the result of dividing the item count by the stated rate.

## Fix

Show each capacity-based estimate's count, rate and resulting duration together, and recalculate it after a change to either input.

## Verification

Checked: an independent recomputation on the committed plan matched all six numeric milestone estimates to the story count over the stated rate. Not checked: whether the rate reflects actual delivery.

## Transferable rule

> Derive capacity-based milestone durations by dividing each milestone's item count by the plan's stated delivery rate, never by feel, and recalculate whenever either input changes.

## Related

[INC-0071](./INC-0071-a-plan-claimed-minutes-denominated-stage-times-fit-inside-a.md)
