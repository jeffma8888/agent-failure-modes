---
id: INC-0719
title: A quotation checker assumed one-based line numbers in a saved change ledger that numbers lines from zero
date: 2026-11-29
classes: [detector-fail-closed]
severity: low
status: open
topic: null
occurrences: 1
---

# INC-0719 - A quotation checker assumed one-based line numbers in a saved change ledger that numbers lines from zero

**Catalog:** [root](../catalog/README.md) / [detector-fail-closed](../catalog/detector-fail-closed/README.md)

**Cost:** The checker's first run stopped. Not stated in the input: any other cost.

## Signature - how you recognise it

A checker that reads line numbers from a saved ledger stops on its first run, because the ledger numbers lines from zero and the checker assumes numbering from one.

## What happened

While verifying a revision, the lead ran a quotation checker that uses a saved change ledger. The checker stopped on its first run because the ledger numbers lines from zero and the checker assumed numbering from one. The input lists the script's assertion among the checks that caught the slips of that verification, without saying which slip each check caught.

## Root cause

The checker assumed that the saved ledger numbers lines from one; the ledger numbers them from zero.

## Why it was hard to see

The input does not say why the numbering was assumed, or how the mismatch showed beyond the stopped run.

## Fix

Rule recorded: assert the indexing of a saved ledger against the file before using it. The input does not say what, if anything, was changed after the first run stopped; it says only that the checker then reported results.

## Verification

Checked: the first run stopped, and the input lists the script's assertion among the checks of that verification. Not stated in the input: which slip the script's assertion caught, or whether a check of the ledger's indexing against the file was added.

## Transferable rule

> Assert the numbering base of a saved ledger's line numbers against the file it describes before a script uses them.

## Related

[INC-0552](./INC-0552-the-walker-helper-produced-two-provisional-mismatches-of-its.md) [INC-0709](./INC-0709-counting-the-empty-field-after-a-final-newline-moved-an-inse.md)
