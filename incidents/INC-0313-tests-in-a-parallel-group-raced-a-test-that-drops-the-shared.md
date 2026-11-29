---
id: INC-0313
title: Tests in a parallel group raced a test that drops the shared inventory
date: 2026-11-01
classes: [test-isolation, concurrency]
severity: medium
status: fixed
topic: test-isolation/green-alone-red-together
occurrences: 1
recurrence_of: INC-0132
---

# INC-0313 - Tests in a parallel group raced a test that drops the shared inventory

**Catalog:** [root](../catalog/README.md) / [test-isolation](../catalog/test-isolation/README.md) / [Green alone, red in the full suite, with another run, or after a merge](../catalog/test-isolation/green-alone-red-together.md)

> **Recurrence of [INC-0132](./INC-0132-vitest-4-ran-projects-in-parallel-and-file-serialization-ins.md).** This record repeats an earlier failure and is kept for history; INC-0132 is the canonical record (2 occurrences in total) and carries the rule to apply.

**Cost:** Minor: caught before it shipped.

## Signature - how you recognise it

A single-file run passed or failed alone while the full parallel run could race.

## What happened

tests placed in a parallel group created shared resources while another test snapshotted and force-dropped the shared inventory, a race that a focused single-file run cannot show

## Root cause

tests placed in a parallel group created shared resources while another test snapshotted and force-dropped the shared inventory, a race that a focused single-file run cannot show

## Why it was hard to see

Each file is correct alone, and the race appears only when two files run at the same time.

## Fix

Put the test that creates shared resources in a serial group with no concurrent inventory reader, and do not treat a focused run as evidence of isolation

## Verification

Checked by the person who reported it. Not checked: whether the new rule prevents recurrence.

## Transferable rule

> A test that creates shared resources goes in a serial group with no concurrent inventory reader; a focused single-file run is not evidence of isolation

## Related

[INC-0132](./INC-0132-vitest-4-ran-projects-in-parallel-and-file-serialization-ins.md) [INC-0305](./INC-0305-a-process-the-sandbox-could-not-see-was-judged-dead-and-its.md) [INC-0321](./INC-0321-a-green-parallel-run-was-cited-although-the-parallel-group-h.md) [INC-0329](./INC-0329-a-pool-saturation-probe-waited-on-a-connection-its-own-adapt.md)
