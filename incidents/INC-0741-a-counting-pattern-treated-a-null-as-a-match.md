---
id: INC-0741
title: A counting pattern treated a null as a match
date: 2026-11-29
classes: [false-green, tooling-paths]
severity: low
status: open
topic: false-green/count-or-total-computed-wrong
occurrences: 1
---

# INC-0741 - A counting pattern treated a null as a match

**Catalog:** [root](../catalog/README.md) / [false-green](../catalog/false-green/README.md) / [A reported count, total or ledger does not match what ran](../catalog/false-green/count-or-total-computed-wrong.md)

**Cost:** One printed count included a match on a null value. Not stated in the input: what was being counted, the count without that match, or whether the figure was used anywhere.

## Signature - how you recognise it

A count taken with a pattern includes a match on a null value.

## What happened

In a cross-review, a curator's count printed 17 because the pattern also matched a null value. Not stated in the input: what was being counted, or how the extra match was noticed; the input lists the tool's own output among the curator's own checks.

## Root cause

The pattern used for the count also matched a null value. Not stated in the input: the pattern, or whether it had been tried against an empty value before the count.

## Why it was hard to see

Not stated in the input: whether anything about the printed figure showed that it included a match on a null value.

## Fix

Rule recorded: test a counting pattern against the empty value. Not stated in the input: whether the pattern was changed or the count was redone.

## Verification

The count printed 17 and the pattern also matched a null value. The input lists the tool's output among the curator's checks, without identifying which slip it exposed. Not stated in the input: the count without the null value or whether the pattern was later tested against an empty value.

## Transferable rule

> Before using a count, test its pattern against the empty value and require no match.

## Related

[INC-0652](./INC-0652-a-matching-line-count-was-reported-as-a-count-of-review-find.md) [INC-0070](./INC-0070-two-reviewers-table-parsers-undercounted-rows-on-escaped-pip.md) [INC-0252](./INC-0252-a-word-grep-reported-a-failure-in-a-passing-log.md) [INC-0287](./INC-0287-an-oracle-that-matches-a-substring-or-a-loose-boundary-can-b.md)
