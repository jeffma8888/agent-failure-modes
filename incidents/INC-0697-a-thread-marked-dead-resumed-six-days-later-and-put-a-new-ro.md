---
id: INC-0697
title: A thread marked dead resumed six days later and put a new round above an approved, append-only review's existing rounds
date: 2026-11-29
classes: [stale-module, delegation]
severity: medium
status: open
topic: null
occurrences: 1
---

# INC-0697 - A thread marked dead resumed six days later and put a new round above an approved, append-only review's existing rounds

**Catalog:** [root](../catalog/README.md) / [stale-module](../catalog/stale-module/README.md)

**Cost:** A committed review file was modified in the working tree: the new round was inserted above its existing rounds despite the append-only rule.

## Signature - how you recognise it

A completion message arrives from a thread recorded as dead, and the working-tree status shows a committed file modified.

## What happened

A teammate thread had been recorded as dead because its model was unavailable, but it still held its original brief. Six days later it was resumed under another model and ran that brief against a review file that had since gained two rounds, an approval and an append-only rule: it wrote its own round at the top and demoted the earlier rounds beneath it. The lead learned of it from the thread's completion message, and then from the working-tree status, which showed a committed file modified. A sibling thread still holds a brief to write, from scratch, a document that is now approved.

## Root cause

A thread logged as dead retained its unused brief and executed it after the target acquired approval and an append-only rule.

## Why it was hard to see

A thread marked dead can look unable to write, even while it retains a brief that can run later.

## Fix

Rules adopted: record a thread that never ran as a queued write; have it closed, or its brief cancelled, before the files it names change status; restore protected bytes from version control and re-attach the new text by a script that proves both parts unchanged.

## Verification

Checked: the lead received the completion message and then saw the committed review file marked modified. The lead then put the committed bytes back, attached the new round beneath them by script and confirmed that the earlier bytes were identical. Not done when this was written: the sibling thread still holds its brief.

## Transferable rule

> Track a never-run write brief as pending; close the thread or cancel the brief before a target's status changes, and if it has already edited the target, restore the protected bytes from version control and append the new material with a script that proves both parts are unchanged.

## Related

[INC-0654](./INC-0654-a-successful-teammate-spawn-masked-zero-turns-on-a-disabled.md) [INC-0558](./INC-0558-two-agents-cancelled-their-queued-heavy-jobs-by-task-id-duri.md) [INC-0390](./INC-0390-a-dispatch-packet-written-for-a-future-branch-went-stale-whe.md) [INC-0635](./INC-0635-a-review-was-assigned-to-a-reviewer-by-role-name-but-the-rev.md)
