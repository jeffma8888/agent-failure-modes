---
id: INC-0723
title: A duplicate checker was first run at its default of five results where the brief asks for the sixth candidate as well
date: 2026-11-29
classes: [tooling-paths, detector-fail-open]
severity: low
status: open
topic: tooling-paths/tool-defaults-not-target
occurrences: 1
---

# INC-0723 - A duplicate checker was first run at its default of five results where the brief asks for the sixth candidate as well

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [The tool's own resolution or defaults, not the target, caused it](../catalog/tooling-paths/tool-defaults-not-target.md)

**Cost:** Not stated in the input: whether a sixth candidate was missed in the first run, or any wrong verdict or rework that followed from it.

## Signature - how you recognise it

A ranked check is run at the tool's default number of results, and the brief asks for more candidates than that default returns.

## What happened

In a cross-review, a curator first ran the duplicate checker at its default of five results. The brief asks for the sixth candidate as well.

## Root cause

The checker was run at its default result limit of five, where the brief asks for the sixth candidate as well. The input does not say why the limit was left at its default.

## Why it was hard to see

Not stated in the input: whether anything in the first run's output showed that it held fewer results than the brief asks for. The input lists the tool's help text among the curator's own checks.

## Fix

Rule stated: read a tool's help for its result limit before a ranked check. Not stated in the input: the limit used in any later run.

## Verification

Checked: the input lists the tool's help text among the curator's own checks, without saying which slip it exposed. Not stated in the input: whether the check was repeated with at least six results, or whether a sixth candidate changed any verdict.

## Transferable rule

> Read a tool's help for its result limit before running a ranked check.

## Related

[INC-0710](./INC-0710-a-tool-deadline-returned-control-before-long-commands-had-fi.md) [INC-0666](./INC-0666-a-reviewer-began-grading-from-partial-reads-a-file-view-clip.md) [INC-0691](./INC-0691-whole-draft-duplicate-queries-missed-three-precedents-that-s.md) [INC-0529](./INC-0529-a-full-run-stopped-at-the-unit-step-because-one-test-hit-the.md)
