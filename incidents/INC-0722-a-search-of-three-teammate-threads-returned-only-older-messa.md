---
id: INC-0722
title: A search of three teammate threads returned only older messages, so three log entries rest on the lead's notes
date: 2026-11-29
classes: [delegation, observability]
severity: low
status: open
topic: delegation/guessed-or-stale-id-name-path
occurrences: 1
---

# INC-0722 - A search of three teammate threads returned only older messages, so three log entries rest on the lead's notes

**Catalog:** [root](../catalog/README.md) / [delegation](../catalog/delegation/README.md) / [A record is guessed or stale, or lives only in a message or worktree](../catalog/delegation/guessed-or-stale-id-name-path.md)

**Cost:** Three log entries rest on the lead's notes, because the search did not return the teammates' latest final messages. Not stated in the input: whether the notes differ from the messages, or the time spent searching.

## Signature - how you recognise it

A log entry about a teammate's run rests on the lead's notes after a search of the teammate's thread for the latest final message returns only older messages.

## What happened

The lead searched three teammate threads for their latest final messages. The search returned only older messages, so three log entries rest on the lead's notes. The input does not say whether the latest messages were found later.

## Root cause

The search meant to find the teammates' latest final messages returned only older messages. Not stated in the input: why it did, or whether a copy of the latest messages existed anywhere else.

## Why it was hard to see

The input lists the dates and content of the search results among its checks. Not stated in the input: why the search returned only older messages or whether it displayed an explicit warning.

## Fix

The three entries rest on the lead's notes. Rule stated: copy a teammate's learnings section into a file when the message arrives, not from memory later.

## Verification

Checked: the search of the three threads returned only older messages; the input lists the dates and content of the search results among its checks. The entries rest on the lead's notes. Not stated in the input: any comparison of the entries with the teammates' latest final messages, which the search did not return, or whether those messages were found later.

## Transferable rule

> Copy a teammate's learnings section into a file when its message arrives; do not write it from memory later.

## Related

[INC-0346](./INC-0346-a-ruling-sent-in-a-message-was-never-written-to-the-ruling-l.md) [INC-0548](./INC-0548-an-activator-could-not-recover-an-earlier-brief-mutant-text.md) [INC-0041](./INC-0041-a-verifier-that-lived-and-answered-can-still-deliver-an-unus.md) [INC-0128](./INC-0128-finished-work-sat-for-hours-because-replies-never-arrived-th.md)
