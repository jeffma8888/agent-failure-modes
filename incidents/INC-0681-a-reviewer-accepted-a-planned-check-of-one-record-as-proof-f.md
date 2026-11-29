---
id: INC-0681
title: A reviewer accepted a planned check of one record as proof for a requirement covering every record
date: 2026-11-27
classes: [spec-and-scope, false-green]
severity: medium
status: mitigated
topic: spec-and-scope/tests-do-not-prove-the-contract
occurrences: 1
---

# INC-0681 - A reviewer accepted a planned check of one record as proof for a requirement covering every record

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [Green tests omit or misstate required behavior](../catalog/spec-and-scope/tests-do-not-prove-the-contract.md)

**Cost:** A finding was marked closed on the wording of a one-record check; the author's deletion diff prompted restoration of the full population.

## Signature - how you recognise it

A review closes a finding by quoting a test line about one instance (the last event, the first item) while the requirement it traces to says every, all or none.

## What happened

A requirement said no audit event could be lost. The revised plan specified a check of only the last event, and the reviewer quoted that line to mark the finding closed. The author's deletion diff led to restoration of the full wording, and the reviewer confirmed the gap. The author and reviewer reported the same closure error.

## Root cause

The closure judgment accepted a test line scoped to one record without checking it against the population named by the requirement.

## Why it was hard to see

The cited line kept the subject and failure condition while changing how many records had to be checked.

## Fix

For each test cited as closing a finding, open the requirement it traces to, name its population word (every, all, none), and accept the test only if it covers that population.

## Verification

Checked: the author restored the requirement's full population wording, and the reviewer confirmed the earlier mismatch. Not checked: whether the expanded test was implemented or run.

## Transferable rule

> Before accepting a test as sufficient evidence of closure, compare the population it covers with the one the source requirement names (every, all, none), and require coverage of the full stated population.

## Related

[INC-0358](./INC-0358-a-restated-rule-gained-a-qualifier-the-original-ruling-never.md) [INC-0061](./INC-0061-exhaustive-test-wording-created-expectations-the-design-neve.md)
