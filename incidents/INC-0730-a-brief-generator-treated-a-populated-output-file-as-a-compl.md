---
id: INC-0730
title: A brief generator treated a populated output file as a completed assignment
date: 2026-11-29
classes: [delegation, false-green]
severity: low
status: mitigated
topic: delegation/finished-on-disk-no-reply
occurrences: 1
---

# INC-0730 - A brief generator treated a populated output file as a completed assignment

**Catalog:** [root](../catalog/README.md) / [delegation](../catalog/delegation/README.md) / [Teammates finished on disk; the reply never came or went unnoticed](../catalog/delegation/finished-on-disk-no-reply.md)

**Cost:** A generated paragraph incorrectly reported that all three modules were complete. It was caught before sending.

## Signature - how you recognise it

A generated cross-review brief says a teammate's assignment is complete because its output file contains text, but the teammate has not reported completion.

## What happened

A generator for three cross-review briefs declared all three modules complete. One curator had not yet reported. Reading the generated paragraph before dispatch exposed the discrepancy.

## Root cause

The generator used file content as the signal that an assignment was finished.

## Why it was hard to see

There was content in the output file even though the curator had not reported completion.

## Fix

The generator now takes the status as a command-line input. The recorded rule is to mark work complete only after the teammate reports it.

## Verification

Checked: reading the generated paragraph before sending showed that it marked all three modules complete while one teammate had not reported. Not stated in the input: whether the changed generator was tested in a later run.

## Transferable rule

> Mark an assignment complete only after its teammate reports completion, and pass that status explicitly to the brief generator; do not infer completion from file content.

## Related

[INC-0128](./INC-0128-finished-work-sat-for-hours-because-replies-never-arrived-th.md)
