---
id: INC-0683
title: A prerequisite audit reported a pass after checking for any document instead of the required one
date: 2026-11-27
classes: [spec-and-scope, false-green]
severity: medium
status: mitigated
topic: spec-and-scope/tests-do-not-prove-the-contract
occurrences: 1
---

# INC-0683 - A prerequisite audit reported a pass after checking for any document instead of the required one

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [Green tests omit or misstate required behavior](../catalog/spec-and-scope/tests-do-not-prove-the-contract.md)

**Cost:** The first audit reported a pass; a subject-specific check found six missing prerequisite paths.

## Signature - how you recognise it

An audit checks that each item reaches some predecessor of the required type and reports a pass, although the plan requires a particular predecessor per item.

## What happened

A dependency audit reported that a plan passed after checking whether each implementation item could reach any design-document item. The plan required each implementation item to reach the document specifying its own subject. A second reviewer checked that subject-specific relationship and found six items that lacked it.

## Root cause

The audit substituted a check for any predecessor of a given type for the required check against a particular predecessor.

## Why it was hard to see

The audit can visit every item and return a real pass for the weaker condition while leaving the required relationship untested.

## Fix

Resolve the required predecessor for each item from its named subject, check reachability to that predecessor, and label the result with the exact relationship the audit tested.

## Verification

Checked: the subject-specific pass found six missing paths after the any-document check passed. Not checked: whether the final plan corrected those paths.

## Transferable rule

> Before reporting a pass, compare the check's exact predicate with the requirement, test the required relationship rather than an easier substitute, and state the predicate actually tested.

## Related

[INC-0098](./INC-0098-an-acyclic-declared-dependency-graph-hid-producer-rows-that.md) [INC-0287](./INC-0287-an-oracle-that-matches-a-substring-or-a-loose-boundary-can-b.md) [INC-0644](./INC-0644-a-brief-said-a-code-block-must-be-byte-identical-to-its-modu.md)
