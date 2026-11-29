---
id: INC-0105
title: A function signature named in the plan but never called by any test shipped ignoring its second argument
date: 2026-10-30
classes: [spec-and-scope, false-green]
severity: medium
status: fixed
topic: spec-and-scope/tests-do-not-prove-the-contract
occurrences: 2
---

# INC-0105 - A function signature named in the plan but never called by any test shipped ignoring its second argument

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [Green tests omit or misstate required behavior](../catalog/spec-and-scope/tests-do-not-prove-the-contract.md)

**Cost:** Minor: caught by a stop rule, a re-check or review before it shipped.

## Signature - how you recognise it

The plan names a parameter that no test exercises.

## What happened

A function signature named in the plan had no test that called it with the second argument, so it could ship silently ignoring that argument.

## Root cause

The signature belonged to a row whose tests never used it.

## Why it was hard to see

Everything passes, and the unused parameter is never observed.

## Fix

Move the signature to the row whose test first calls it, or add the test.

## Verification

Checked by the engineer, reviewer or lead who reported it. Not checked: whether the new rule prevents recurrence.

## Transferable rule

> Every planned parameter needs a test that makes it matter.

## Recurrences

Occurrences: 2. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-27 - A plan's decision story made a ruling that no later story's acceptance tested, so the implementation could ignore it unseen; found by a pass over every item the plan decides. Rule adopted: every decision a story makes needs a later story whose acceptance tests it.
