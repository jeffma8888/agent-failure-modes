---
id: INC-0212
title: A relative path was resolved against the wrong root
date: 2026-10-31
classes: [tooling-paths]
severity: medium
status: fixed
topic: tooling-paths/path-resolves-from-wrong-root
occurrences: 4
---

# INC-0212 - A relative path was resolved against the wrong root

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [A relative path or link resolves from a different root than assumed](../catalog/tooling-paths/path-resolves-from-wrong-root.md)

**Cost:** Minor: caught before it shipped.

## Signature - how you recognise it

The command was refused for a path it did not name.

## What happened

A relative path that climbs into a sibling worktree was resolved by the permission checker against the workspace root and landed outside it.

## Root cause

A relative path that climbs into a sibling worktree was resolved by the permission checker against the workspace root and landed outside it.

## Why it was hard to see

The path is right from the current directory.

## Fix

Use absolute paths

## Verification

Checked by the person who reported it. Not checked: whether the new rule prevents recurrence.

## Transferable rule

> Use absolute paths when working across worktrees

## Recurrences

Occurrences: 4. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A review command tried to write a relative scratch path after changing directories. The resolved destination was outside the intended workspace and the write was refused.
- 2026-11-29 - In a cross-review, a file view chained after a change of directory resolved from the wrong root. The input lists the tool's output among the curator's checks. Not stated in the input: whether the file was reopened from the intended root.
- 2026-11-29 - In a curation run, a file-view call resolved a relative path from the workspace root; the input lists the tool's error among the checks. Rule here: use absolute paths with file tools.

## Related

[INC-0165](./INC-0165-a-shell-variable-followed-by-a-colon-and-a-letter-became-a-h.md)
