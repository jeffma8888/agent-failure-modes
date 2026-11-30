---
id: INC-0711
title: An anchored insertion put a script statement before the definition it needed
date: 2026-11-29
classes: [tooling-paths]
severity: low
status: mitigated
topic: tooling-paths/edit-or-match-hit-wrong-bytes
occurrences: 2
---

# INC-0711 - An anchored insertion put a script statement before the definition it needed

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [An edit anchor or text match hit different bytes than you meant](../catalog/tooling-paths/edit-or-match-hit-wrong-bytes.md)

**Cost:** The generator stopped, and the line move was followed by one retry.

## Signature - how you recognise it

The first run after an anchored insertion stops on an undefined name in the inserted line.

## What happened

An edit inserted a line in a brief generator above the definition the line needed. The next run stopped on an undefined name. The line was moved and the script was retried once.

## Root cause

The insertion landed ahead of the definition it depended on.

## Why it was hard to see

The input does not say why the dependency was missed when selecting the anchor.

## Fix

Move the line below the definition. Use the line the insertion must follow as its anchor and run the edited script before relying on it.

## Verification

The next run exposed the undefined name, and there was one retry after the move. The input does not say what the retry produced.

## Transferable rule

> Anchor an insertion to the line it must follow rather than the nearest unique text; run the edited script before relying on it.

## Recurrences

Occurrences: 2. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A merge script inserted repeat entries into two evidence lists by taking the first list end after the id. The build stopped before generation. The lead restored the source and anchored on the repeats key; a new pre-write comparison failed on the first affected record under the old logic.
