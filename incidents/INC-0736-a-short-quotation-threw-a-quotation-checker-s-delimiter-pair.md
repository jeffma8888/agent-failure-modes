---
id: INC-0736
title: A short quotation threw a quotation checker's delimiter pairing out of sync
date: 2026-11-29
classes: [detector-fail-closed]
severity: low
status: open
topic: null
occurrences: 1
---

# INC-0736 - A short quotation threw a quotation checker's delimiter pairing out of sync

**Catalog:** [root](../catalog/README.md) / [detector-fail-closed](../catalog/detector-fail-closed/README.md)

**Cost:** Nine failures in the first correction checks came from the quotation pattern. None of the failures was sent to the author.

## Signature - how you recognise it

A quotation checker with a minimum match length starts testing the prose between quotes after encountering a very short quotation.

## What happened

On the first correction runs, a two-letter quotation did not satisfy the checker's minimum length. The quotation marks were paired out of phase, so text between quotations was tested as quoted text.

## Root cause

The pattern used a minimum length while pairing quotation marks, so a short quoted span disrupted the pairing.

## Why it was hard to see

The failed checks concerned text between quotations, not just the short quoted term.

## Fix

Rule recorded: pair quotation marks by strict alternation rather than by span length.

## Verification

Checked: every failed check was read before any defect was reported; nine failures were traced to this pattern. Not stated in the input: whether strict alternation was implemented or tested.

## Transferable rule

> Pair quotation marks by strict opening and closing alternation; do not let a minimum span length change which marks are paired.

## Related

[INC-0685](./INC-0685-sentence-punctuation-changed-the-bytes-inside-purportedly-ex.md) [INC-0719](./INC-0719-a-quotation-checker-assumed-one-based-line-numbers-in-a-save.md)
