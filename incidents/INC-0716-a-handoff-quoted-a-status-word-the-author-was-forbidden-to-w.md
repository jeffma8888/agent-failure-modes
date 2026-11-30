---
id: INC-0716
title: A handoff quoted a status word the author was forbidden to write
date: 2026-11-29
classes: [delegation, spec-and-scope]
severity: low
status: open
topic: delegation/order-collides-with-rule-or-guard
occurrences: 1
---

# INC-0716 - A handoff quoted a status word the author was forbidden to write

**Catalog:** [root](../catalog/README.md) / [delegation](../catalog/delegation/README.md) / [Your order collided with a tool rule, permission ceiling, guard or pin](../catalog/delegation/order-collides-with-rule-or-guard.md)

**Cost:** A handoff bullet initially included a forbidden status word. The input does not say whether anyone relied on it or whether it caused rework.

## Signature - how you recognise it

A handoff includes a forbidden status word inside a quotation.

## What happened

In one revision run, a handoff bullet quoted a status word that the brief forbade the author to write. The author's final forbidden-word scan caught it.

## Root cause

The forbidden word appeared inside a quotation in the handoff. The input does not say why the author included it.

## Why it was hard to see

The word was quoted rather than written as an unquoted status. The input does not say whether that distinction affected the author's choice.

## Fix

The recorded change is to scan for forbidden words after each edit, not just at the end.

## Verification

The author checked for forbidden words in the final scan. The input does not say whether the after-each-edit check was then adopted or tested.

## Transferable rule

> Scan the handoff for forbidden words after every edit, including words inside quotations.

## Related

[INC-0655](./INC-0655-a-delegation-brief-contained-examples-forbidden-by-its-own-r.md) [INC-0686](./INC-0686-a-final-edit-made-a-reported-check-total-stale.md)
