---
id: INC-0678
title: A per-row prerequisite sweep read acceptance cells and exit tests but not the section that assigns each row its test level
date: 2026-11-29
classes: [delegation, spec-and-scope]
severity: medium
status: mitigated
topic: delegation/brief-or-plan-left-a-gap
occurrences: 3
---

# INC-0678 - A per-row prerequisite sweep read acceptance cells and exit tests but not the section that assigns each row its test level

**Catalog:** [root](../catalog/README.md) / [delegation](../catalog/delegation/README.md) / [The brief or plan left a gap the worker fell through](../catalog/delegation/brief-or-plan-left-a-gap.md)

**Cost:** The reviewer's audit left out the verification section for three rounds; reading it on the fourth round found four stories that must run against the installed stack and did not depend on it.

## Signature - how you recognise it

A plan audit says every row reaches its prerequisites, yet a separate section of the same document (a verification or test-level section) assigns some rows to an environment they do not depend on.

## What happened

An author checking prerequisites for every story read its acceptance cells and exit tests but overlooked the separate verification section, which assigns scenarios to stories that must run against the installed stack. The reviewer used the same two inputs through three rounds. On the fourth, prompted by the author's open questions, the reviewer read the verification section and found four stories missing that dependency. The same input omission affected both audits.

## Root cause

Both audits drew row obligations from acceptance cells and exit tests and left out the scenario-to-story assignments in the verification section.

## Why it was hard to see

The environment assignment is recorded separately from the acceptance cells and exit tests, and is organized by scenario rather than by story.

## Fix

Before a sweep, list every place the document makes a promise about a row (acceptance, exit tests, verification or test-level assignments) and sweep each; read each row together with the test level the document assigns to it.

## Verification

Checked: the author's re-read exposed the omitted verification section, and reading that section revealed four missing dependencies to the reviewer. Not checked: whether the dependencies were corrected or the final audit covered all obligations.

## Transferable rule

> Before sweeping a per-row property, list every place the document makes that kind of promise about a row (acceptance, exit tests, verification or test-level assignments) and sweep all of them; read each row together with the test level the document assigns to it.

## Recurrences

Occurrences: 3. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A plan reviewer's audit of which tests must depend on the installed stack read a verification table's evidence column and missed a test named in its column of steps to run there; the author, applying the repairs, listed it as a candidate it had not fixed. Audit the run column on its own.
- 2026-11-29 - A plan reviewer, having corrected from a verification table's evidence column to its column of steps a reviewer runs, treated that second column as the whole assignment; a third column names a case neither of the others assigns to any test. Reconciling all three with the exit tests exposed it.

## Related

[INC-0098](./INC-0098-an-acyclic-declared-dependency-graph-hid-producer-rows-that.md)
