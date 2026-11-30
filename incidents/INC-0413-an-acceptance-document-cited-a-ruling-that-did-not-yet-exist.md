---
id: INC-0413
title: An acceptance document cited a ruling that did not yet exist when it was signed
date: 2026-11-02
classes: [spec-and-scope]
severity: low
status: fixed
topic: spec-and-scope/claims-outrun-available-evidence
occurrences: 2
---

# INC-0413 - An acceptance document cited a ruling that did not yet exist when it was signed

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [Claims or instructions say more than the evidence supports](../catalog/spec-and-scope/claims-outrun-available-evidence.md)

**Cost:** A signed record pointed at text that could still change or never be written.

## Signature - how you recognise it

A signed record referred to a ruling that was not yet written.

## What happened

an acceptance document cited a ruling that did not yet exist when it was signed

## Root cause

the ruling was expected and cited as if it had been made

## Why it was hard to see

The citation read like any other, and the ruling followed within minutes.

## Fix

Cite only rulings that exist at signing, or write that the item is to be ruled

## Verification

Checked by the lead. Not checked: whether the new rule prevents recurrence.

## Transferable rule

> A signed record cites only rulings that exist, or says the item is to be ruled

## Recurrences

Occurrences: 2. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - In a cross-review, verdict entries were written before the findings they point to, so for a while one cell promised a wording change that had not been identified. Rule: write a pointer only when its target exists.

## Related

[INC-0390](./INC-0390-a-dispatch-packet-written-for-a-future-branch-went-stale-whe.md) [INC-0376](./INC-0376-a-signed-design-heading-outranked-a-plan-census-parenthetica.md)
