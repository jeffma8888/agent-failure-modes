---
id: INC-0710
title: A tool deadline returned control before long commands had finished
date: 2026-11-29
classes: [tooling-paths, stage-timeout]
severity: low
status: open
topic: tooling-paths/tool-defaults-not-target
occurrences: 2
---

# INC-0710 - A tool deadline returned control before long commands had finished

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [The tool's own resolution or defaults, not the target, caused it](../catalog/tooling-paths/tool-defaults-not-target.md)

**Cost:** Two read-only checks finished in the background after returning output without its tail; in a cross-review two foreground calls were promoted to the background. Not stated in the input: any wrong verdict or rework from these events or from the commands cut in the curation run.

## Signature - how you recognise it

A tool returns at its time limit before a command has finished; the first output can look complete.

## What happened

In a plan revision run, two read-only checks ran past the tool's time limit and finished in the background. Their first output looked complete but lacked its tail. In a cross-review, two foreground calls ran past the default deadline and were promoted to the background. In a separate curation run, commands cut at the tool's time limit looked complete; the input does not say whether they later finished or whether anyone used the initial output.

## Root cause

The checks and foreground calls outlasted the tool's deadline; in the cross-review that deadline was the default. In the curation run the commands cut at the deadline looked complete; the input does not say why.

## Why it was hard to see

In the plan revision and curation runs, the first output or cut commands looked complete. The input does not say what the tool showed at the curation cut or whether the cross-reviewer knew how long the calls would run.

## Fix

Set a foreground timeout explicitly on calls that may run long. Confirm the command finished before using the output; if it continues in the background, wait for completion.

## Verification

The missing tail exposed the incomplete first output, and the two read-only checks finished in the background. The cross-review records two promotions. The curation run records a re-read of the drafts against their sources, but not how the time-limit cut was detected. The input does not say whether an explicit-timeout retry was tested or whether any draft or verdict used unfinished output.

## Transferable rule

> Set an explicit foreground timeout on a call that may run long, and check that the command has finished before using its output; if the task continues in the background, wait for completion.

## Recurrences

Occurrences: 2. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A duplicate-check batch in a curation run moved to the background despite a 35-second deadline. The curator waited for the completion notice before using its rankings.

## Related

[INC-0666](./INC-0666-a-reviewer-began-grading-from-partial-reads-a-file-view-clip.md) [INC-0590](./INC-0590-a-full-acceptance-run-stopped-at-a-step-hang-limit-with-ever.md) [INC-0469](./INC-0469-a-long-acceptance-run-launched-with-a-detached-command-insid.md)
