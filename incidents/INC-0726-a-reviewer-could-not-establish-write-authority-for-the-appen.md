---
id: INC-0726
title: A reviewer could not establish write authority for the append its brief asked for, and left its finished section in a scratch file
date: 2026-11-29
classes: [delegation, checkpoint]
severity: low
status: open
topic: delegation/order-collides-with-rule-or-guard
occurrences: 1
---

# INC-0726 - A reviewer could not establish write authority for the append its brief asked for, and left its finished section in a scratch file

**Catalog:** [root](../catalog/README.md) / [delegation](../catalog/delegation/README.md) / [Your order collided with a tool rule, permission ceiling, guard or pin](../catalog/delegation/order-collides-with-rule-or-guard.md)

**Cost:** The append was carried out by the lead after it checked the scratch file. The input does not state a time cost.

## Signature - how you recognise it

A reviewer reports in its first lines that it could not establish write authority for an append its brief asked for, and its finished output exists only in a scratch file.

## What happened

A brief named the review file and asked a reviewer to append its section to it. The reviewer finished the section, with its findings, rulings and evidence rows, in a scratch file and did not append it, reporting that it could not establish write authority for the append. It left the review file and the document unchanged and said so in the first lines of its message. The lead checked the scratch file for headings, counts and the absence of private paths and names, spot-checked four findings against its own full fetches of nine pages, where all checks but one passed and the one failure was the lead's own pattern, and appended the scratch bytes unchanged.

## Root cause

The reviewer could not establish write authority for the append, although the brief named the file and asked for the append. The input does not say what the brief said about write authority; the rule it records asks that a brief say in so many words that the teammate may write the file.

## Why it was hard to see

Not stated in the input: what made the write authority hard to establish, or what the reviewer tried in order to establish it.

## Fix

The reviewer said so in the first lines of its message and left a complete scratch file; the lead checked it and appended its bytes unchanged, with size and hash checks before and after. Rule recorded: a brief that asks for an append says in so many words that the teammate may write that file.

## Verification

Checked: the reviewer's first lines, the lead's size and hash checks before and after the append, the scratch file's headings and counts, and four findings against full fetches of nine pages. Not stated in the input: why the write authority could not be established.

## Transferable rule

> When a brief asks a teammate to append to a file, say in so many words that it may write that file; a teammate that cannot write it says so in its first lines and leaves its complete, checked output in a scratch file.

## Related

[INC-0331](./INC-0331-a-job-edited-a-file-outside-its-brief.md) [INC-0593](./INC-0593-a-packet-author-who-could-not-read-the-rulings-file-marked-e.md) [INC-0697](./INC-0697-a-thread-marked-dead-resumed-six-days-later-and-put-a-new-ro.md)
