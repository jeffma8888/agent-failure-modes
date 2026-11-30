---
id: INC-0703
title: A repair gave two tests the deployment they run on, but the path that reads back the state they assert was outside their dependencies
date: 2026-11-29
classes: [spec-and-scope]
severity: medium
status: mitigated
topic: spec-and-scope/missing-or-late-prerequisites
occurrences: 1
---

# INC-0703 - A repair gave two tests the deployment they run on, but the path that reads back the state they assert was outside their dependencies

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [A planned step cannot run because its prerequisite is missing](../catalog/spec-and-scope/missing-or-late-prerequisites.md)

**Cost:** Two tests were still not runnable after the repair that added their deployment. The input does not state a time cost.

## Signature - how you recognise it

A repair adds the deployment a test runs on, and the test still cannot run, because the path that reads back the state it asserts is not among its dependencies.

## What happened

During a plan review, a repair added the deployment a test runs on. It did not make two of the tests runnable: each must also read back the state it asserts, and the path that reads that state was outside their dependencies. The gap was found by checking the observer of each asserted state separately from its producer.

## Root cause

The repair supplied where the tests run, but not what reads back the state they assert; these are separate prerequisites, and the reading path was not among the tests' dependencies.

## Why it was hard to see

Where a test runs, what produces its state and what reads that state back are separate prerequisites, so a repair that adds where the test runs does not supply the path that reads the state; the gap showed when the observer of each asserted state was checked separately from its producer.

## Fix

Check the observer of each asserted state separately from its producer. Rule adopted: for each assertion a test makes, check three prerequisites separately: what produces the state, what reads it, and where it runs.

## Verification

Checked: checking each asserted state's observer separately from its producer showed that two tests lacked the reading path. Not stated in the input: whether the reading path was added to their dependencies, or whether the tests were then run.

## Transferable rule

> For each assertion a test makes, check three prerequisites separately: what produces the asserted state, what reads it back, and where the test runs; a repair that supplies one of them does not show that the other two are present.

## Related

[INC-0297](./INC-0297-a-test-needed-a-second-account-that-the-minimal-seed-did-not.md) [INC-0678](./INC-0678-a-per-row-prerequisite-sweep-read-acceptance-cells-and-exit.md)
