---
id: INC-0258
title: A failed closing run could leave a signed record public
date: 2026-11-01
classes: [false-green, checkpoint]
severity: medium
status: fixed
topic: false-green/green-but-cases-never-ran
occurrences: 1
---

# INC-0258 - A failed closing run could leave a signed record public

**Catalog:** [root](../catalog/README.md) / [false-green](../catalog/false-green/README.md) / [The gate was green but the cases it vouches for never executed](../catalog/false-green/green-but-cases-never-ran.md)

**Cost:** Minor: caught before it shipped.

## Signature - how you recognise it

Publishing came before the closing check.

## What happened

A closing record was at risk of being merged and uploaded before the exact-closing checks ran on it.

## Root cause

A closing record was at risk of being merged and uploaded before the exact-closing checks ran on it.

## Why it was hard to see

The record looks final once signed.

## Fix

Commit the closing record locally, run the exact-closing checks on it, and only then merge and upload

## Verification

Checked by the person who reported it. Not checked: whether the new rule prevents recurrence.

## Transferable rule

> Run the exact-closing checks on a local closing record before merging and uploading it

## Related

[INC-0149](./INC-0149-marker-sha-reviewer-approval-scope-successor-closure-and-act.md)
