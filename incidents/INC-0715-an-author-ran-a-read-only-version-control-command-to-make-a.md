---
id: INC-0715
title: An author ran a read-only version-control command to make a baseline copy although its brief says the author does not run version control
date: 2026-11-29
classes: [delegation]
severity: low
status: open
topic: delegation/order-collides-with-rule-or-guard
occurrences: 2
---

# INC-0715 - An author ran a read-only version-control command to make a baseline copy although its brief says the author does not run version control

**Catalog:** [root](../catalog/README.md) / [delegation](../catalog/delegation/README.md) / [Your order collided with a tool rule, permission ceiling, guard or pin](../catalog/delegation/order-collides-with-rule-or-guard.md)

**Cost:** No consequence is stated in the input; the command was read-only.

## Signature - how you recognise it

An author whose brief says it does not run version control runs a read-only version-control command to make a baseline copy during a revision.

## What happened

During one revision run, an author ran a read-only version-control command to make a baseline copy, although the brief says the author does not run version control. It was one of five slips recorded for that run.

## Root cause

The author ran a prohibited version-control command to make a baseline copy. The recorded alternative is to copy the file to scratch before the first edit and diff against that copy. The input does not say why the author chose the command.

## Why it was hard to see

The command was read-only. Not stated in the input: whether that is why the author ran it.

## Fix

Rule recorded: copy the file to scratch before the first edit and diff against the copy. The input does not report any other change.

## Verification

Checked: the input records the run's slips as caught by the author itself, by a final scan for forbidden words, a recount of bullets, and re-reads of position claims and quotations. Not stated in the input: which check exposed this one, which command was run, or whether anyone else examined it.

## Transferable rule

> When a brief says you do not run version control, make your baseline by copying the file to scratch before the first edit and diff against that copy; a read-only version-control command is still one the brief rules out.

## Recurrences

Occurrences: 2. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - An author appended a version query for a forbidden version-control program to a diff command by reflex, even though the brief ruled out read-only calls too. The query touched no repository.

## Related

[INC-0489](./INC-0489-a-rule-written-in-teammate-briefs-was-broken-by-the-lead-in.md)
