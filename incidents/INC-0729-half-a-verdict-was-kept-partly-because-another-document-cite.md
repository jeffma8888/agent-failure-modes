---
id: INC-0729
title: Half a verdict was kept partly because another document cites it, and the replacement offered for it went untested until a correction pass
date: 2026-11-29
classes: [false-green, spec-and-scope]
severity: low
status: open
topic: false-green/proxy-artifact-cited-as-evidence
occurrences: 1
---

# INC-0729 - Half a verdict was kept partly because another document cites it, and the replacement offered for it went untested until a correction pass

**Catalog:** [root](../catalog/README.md) / [false-green](../catalog/false-green/README.md) / [An artifact that looks like evidence was cited but proves no fact](../catalog/false-green/proxy-artifact-cited-as-evidence.md)

**Cost:** The half verdict stood until a correction pass tested the replacement, which proved supported and claimed less than the words it replaced. The input does not state a time cost.

## Signature - how you recognise it

A sentence is kept, or a proposed replacement set aside, on the ground that another document cites the sentence, and the replacement is not tested against the sources.

## What happened

An author kept the second half of a verdict partly on the ground that another document cites it, and the reviewer's replacement for that half was not tested against the sources. The lead found it by reading the verdict. Tested on the correction pass, the replacement was supported and claimed less than the words it replaced.

## Root cause

Another document's reliance on the sentence was treated as a ground for keeping it, in place of a test of the sentence and of its replacement against the sources.

## Why it was hard to see

Not stated in the input: why another document's citation was treated as a ground, or why the replacement was not tested before the correction pass.

## Fix

On the correction pass the replacement was tested against the sources, was supported and claimed less than the words it replaced. Rule recorded: that another document rests on a sentence is no ground for keeping it; test the sentence against its sources, then carry the change to the other document in a handoff.

## Verification

Checked: the replacement was tested against the sources on the correction pass and found supported. Not stated in the input: whether the change was carried to the document that cites the sentence.

## Transferable rule

> Never keep a sentence because another document cites it: test the sentence, and any replacement offered for it, against their sources, and when the sentence changes, carry the change to the citing document as a handoff.

## Related

[INC-0658](./INC-0658-facts-were-cited-to-a-neighbouring-page-that-does-not-state.md) [INC-0694](./INC-0694-a-pre-relay-simulation-found-an-unlisted-capability-in-one-r.md)
