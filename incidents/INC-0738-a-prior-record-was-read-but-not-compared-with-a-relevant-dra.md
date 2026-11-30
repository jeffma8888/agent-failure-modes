---
id: INC-0738
title: A prior record was read but not compared with a relevant draft
date: 2026-11-29
classes: [detector-fail-open, spec-and-scope]
severity: low
status: open
topic: detector-fail-open/coverage-and-controls-not-proven
occurrences: 1
---

# INC-0738 - A prior record was read but not compared with a relevant draft

**Catalog:** [root](../catalog/README.md) / [detector-fail-open](../catalog/detector-fail-open/README.md) / [The checker ran but its target coverage is unproven](../catalog/detector-fail-open/coverage-and-controls-not-proven.md)

**Cost:** The nearest existing record to one new record surfaced only at rank 7 of the final duplicate check. Not stated in the input: whether its surfacing changed the item's disposition, or the time spent.

## Signature - how you recognise it

A final duplicate check lists, well below its first results, a record whose page had already been read without being tested against the item being checked.

## What happened

In a curation run, the page of an existing record had been read without being tested against one of the curator's items, a new record. That existing record was the nearest one to the new record, and it surfaced only at rank 7 of the final duplicate check. The input lists the final duplicate check among the curator's own checks.

## Root cause

A page that had been read was not tested against an item it could bear on. Not stated in the input: what the page had been read for, or why it was not tested against that item.

## Why it was hard to see

Not stated in the input: why the page was not tested against that item when it was read. What the input gives is that the page had been read earlier, and that the record surfaced only at rank 7 of the final duplicate check.

## Fix

Rule recorded: test each page you read against every item it could bear on. Not stated in the input: what was done once the record surfaced.

## Verification

Checked: the final duplicate check ranked the previously read record seventh for this item; the input calls it the nearest record. Not stated in the input: whether this changed the disposition, whether other prior reads were tested against other items, or whether a second reader checked the result.

## Transferable rule

> Before deciding that an item is new, compare each prior record you have read with every item it could cover.

## Related

[INC-0714](./INC-0714-drafts-and-citations-were-written-without-the-reads-they-dep.md) [INC-0691](./INC-0691-whole-draft-duplicate-queries-missed-three-precedents-that-s.md)
