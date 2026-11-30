---
id: INC-0207
title: Three sends failed because a packed string went out as one argument
date: 2026-10-30
classes: [tooling-paths, delegation]
severity: medium
status: fixed
topic: tooling-paths/zsh-expansion-surprises
occurrences: 8
---

# INC-0207 - Three sends failed because a packed string went out as one argument

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [zsh reads your variable differently: colon modifier, word split, array](../catalog/tooling-paths/zsh-expansion-surprises.md)

**Cost:** Minor: caught before it shipped.

## Signature - how you recognise it

The sends failed with exit 1.

## What happened

In zsh an unquoted variable does not word split, so a loop that does set -- on a packed string sent the whole string as one argument.

## Root cause

In zsh an unquoted variable does not word split, so a loop that does set -- on a packed string sent the whole string as one argument.

## Why it was hard to see

The same code works in other shells.

## Fix

Redo with a function taking real arguments, and check the exit status of every send

## Verification

Checked by the person who reported it. Not checked: whether the new rule prevents recurrence.

## Transferable rule

> Check the exit status of every send, and pass real arguments, not a packed string

## Recurrences

Occurrences: 8. Repeats of this failure are recorded here instead of as new incidents.

- [INC-0636](./INC-0636-a-shell-loop-meant-to-send-four-messages-sent-none-because-t.md) - 2026-11-10 - A shell loop meant to send four messages sent none, because the shell does not split an unquoted variable into words
- 2026-11-12 - While bisecting launch flags for a hung app, a set of flags held in one unquoted variable was passed to env under zsh, which does not word-split it, so every variant ran with the same single malformed argument and the bisect could not tell the variants apart.
- 2026-11-27 - A shell passed three paths packed into one scalar as one nonexistent path. The pre-commit diff was empty instead of covering the three changed files; its empty summary exposed the argument error.
- 2026-11-29 - A review loop assumed that a space-delimited scalar would expand to separate words. Missing output files exposed the failure; arrays or explicit arguments were the prescribed replacement.
- 2026-11-29 - An author's shell loop over an unquoted variable did not split it into words. Self-reported; the input lists the commands' own output among its checks and was recorded from notes of the author's final message, which was not re-read. Rule: in this shell, loop over an array, not an unquoted string.
- 2026-11-29 - In a cross-review, a loop over an unquoted list passed all ids as one argument, in the job that reviewed a repeat of that mechanism. The input lists the tool's output among the curator's checks. Not stated in the input: whether the loop was rerun.
- 2026-11-29 - In an authoring run, a shell loop over pairs did not split words. The input lists empty or unreadable output among the checks and says the slip was caught before any edit used the output. Use an array or a script.

## Related

[INC-0165](./INC-0165-a-shell-variable-followed-by-a-colon-and-a-letter-became-a-h.md)
