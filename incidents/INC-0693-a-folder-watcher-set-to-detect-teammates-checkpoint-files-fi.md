---
id: INC-0693
title: A folder watcher set to detect teammates' checkpoint files fired three times on its owner's own writes to the same folder
date: 2026-11-27
classes: [detector-fail-closed, delegation]
severity: low
status: open
topic: null
occurrences: 1
---

# INC-0693 - A folder watcher set to detect teammates' checkpoint files fired three times on its owner's own writes to the same folder

**Catalog:** [root](../catalog/README.md) / [detector-fail-closed](../catalog/detector-fail-closed/README.md)

**Cost:** Three irrelevant wake-ups, identified by reading the reported folder changes.

## Signature - how you recognise it

A watcher on a shared folder wakes its owner, and the change it reports is a file the owner wrote.

## What happened

A lead set a watcher on a folder to detect the checkpoint files its teammates would write there. The lead also wrote files into the same folder. The watcher fired three times on the lead's own files, and none of the wake-ups carried news. The lead found this by reading each delta.

## Root cause

The watcher covered the folder, so it treated three changes to files written by its owner as triggers even though they were not the expected checkpoints.

## Why it was hard to see

A wake-up looks like a teammate reporting in; only reading the delta shows that it is the owner's own write.

## Fix

The input recommends restricting the watcher to the expected checkpoint paths; no reconfiguration is reported.

## Verification

Checked: the lead read each of the three deltas and none carried news. Not stated in the input: whether the watcher was pointed at exact paths afterwards.

## Transferable rule

> Watch the exact paths of the expected checkpoint files instead of monitoring an entire folder that the watcher's owner also writes to.

## Related

[INC-0066](./INC-0066-a-worker-s-end-of-run-cleanup-deleted-a-shared-scratch-direc.md)
