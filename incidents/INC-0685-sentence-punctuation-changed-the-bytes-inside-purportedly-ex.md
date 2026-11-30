---
id: INC-0685
title: Sentence punctuation changed the bytes inside purportedly exact quotes
date: 2026-11-27
classes: [spec-and-scope, false-green]
severity: low
status: mitigated
topic: spec-and-scope/records-drift-or-lose-provenance
occurrences: 2
---

# INC-0685 - Sentence punctuation changed the bytes inside purportedly exact quotes

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [A cited baseline, count, line, or digest no longer matches its source](../catalog/spec-and-scope/records-drift-or-lose-provenance.md)

**Cost:** Several evidence excerpts needed correction during one review. No elapsed time or downstream misreading was reported.

## Signature - how you recognise it

An exact-span check cannot find the text inside the quotation marks, but finds it when surrounding sentence punctuation is removed.

## What happened

In a first evidence pass, a reviewer embedded short source excerpts in review sentences and put the sentences' punctuation inside several of the quotation marks, so those fragments no longer matched the source bytes. The reviewer's own exact-span check of every quote caught the affected spans.

## Root cause

The punctuation convention for surrounding prose was applied to material meant to remain verbatim.

## Why it was hard to see

The sentence reads smoothly and the extra punctuation looks ordinary; a reader checking for equivalent meaning rather than literal identity may not notice the difference.

## Fix

Keep punctuation added by the reviewer outside the quotation marks and compare the complete quoted fragment with the source after rendering the review sentence.

## Verification

The reviewer checked every excerpt against an exact source span and identified the mismatches. No later check of compliance with the new rule was reported.

## Transferable rule

> Keep added punctuation outside verbatim quotes and verify the complete text inside each pair of quotation marks against a contiguous span of the source.

## Recurrences

Occurrences: 2. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - In a handoff, an author removed an ellipsis from inside a quotation. Caught by the author's own re-read of each quotation against its page. Rule restated: a quotation is character-exact, or it is a paraphrase without quotation marks.

## Related

[INC-0642](./INC-0642-a-quote-check-passed-on-the-collector-s-own-annotations-beca.md) [INC-0657](./INC-0657-documentation-urls-were-cited-from-memory-five-links-returne.md)
