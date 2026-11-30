---
id: INC-0733
title: A read-back search could not see a brief queued for a busy teammate
date: 2026-11-29
classes: [delegation, observability]
severity: low
status: open
topic: delegation/finished-on-disk-no-reply
occurrences: 1
---

# INC-0733 - A read-back search could not see a brief queued for a busy teammate

**Catalog:** [root](../catalog/README.md) / [delegation](../catalog/delegation/README.md) / [Teammates finished on disk; the reply never came or went unnoticed](../catalog/delegation/finished-on-disk-no-reply.md)

**Cost:** The immediate search returned no result for the brief. Not stated in the input: how long the brief remained queued.

## Signature - how you recognise it

A search right after sending a brief returns no copy of the message while its recipient is busy.

## What happened

The lead sent a brief to a busy teammate and searched for it immediately. The search did not find the queued brief. The teammate's reply supplied the delivery check.

## Root cause

A queued message is not searchable until the teammate takes it.

## Why it was hard to see

A search made while the message is still queued returns no message to read back.

## Fix

Use the teammate's reply to confirm delivery rather than a search run straight after sending.

## Verification

Checked: the immediate search did not find the brief, and the input lists the teammate's reply as the delivery check. Not stated in the input: whether another search was run after the reply.

## Transferable rule

> Confirm delivery of a queued brief from the recipient's reply, not from a search issued immediately after sending.

## Related

[INC-0695](./INC-0695-an-author-s-final-message-was-the-unexpanded-text-of-a-comma.md) [INC-0722](./INC-0722-a-search-of-three-teammate-threads-returned-only-older-messa.md)
