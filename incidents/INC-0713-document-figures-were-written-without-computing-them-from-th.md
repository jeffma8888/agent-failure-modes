---
id: INC-0713
title: Document figures were written without computing them from the underlying source at the time of writing
date: 2026-11-29
classes: [spec-and-scope, false-green]
severity: low
status: mitigated
topic: spec-and-scope/records-drift-or-lose-provenance
occurrences: 9
---

# INC-0713 - Document figures were written without computing them from the underlying source at the time of writing

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [A cited baseline, count, line, or digest no longer matches its source](../catalog/spec-and-scope/records-drift-or-lose-provenance.md)

**Cost:** The lead recomputed one count before sending and replaced a typed line number and a copied line count with computed values. A review's stated byte delta was one byte too high. Not stated in the input: whether the brief with the typed line number had been sent or whether anyone acted on an incorrect figure.

## Signature - how you recognise it

A document states a count, line number or byte delta taken from an earlier computation, typed in, copied from a report header or written before the calculation that produces it.

## What happened

Three entries from the same day are covered here. In the first, a brief used an earlier script's count of lines in a log section. The count treated the empty field after the final newline as a line, making it one too high; the lead recomputed it from the file before sending. In the second, a generated brief gave a typed line number that was one off. The lead's notes also copied a line count of 397 from a reviewer's header, although that review cites lines beyond 397 and the file contains 414 lines. The lead found both by recomputing from the file while writing the next brief generator and replaced both with values computed by the writing script. In a separate review, a byte delta was written as +10 before it was computed; computed, it was +9. The input lists a pre-append assertion among that review's checks and does not say which slip it exposed.

## Root cause

The first count was carried over from an earlier script, which counted the empty field after the terminal newline. The second entry used a typed line number and a line count copied from a reviewer's header instead of computing them from the file. The byte delta was written before calculation. The input identifies the second brief entry as repeating the first cause.

## Why it was hard to see

The first count and the typed line number were off by one; the copied count stood in the reviewer's header despite the review citing lines beyond it. Not stated in the input: why any of the figures were first written without checking them against the source.

## Fix

The first count was recomputed from the file before sending; the typed line number and copied line count were replaced with values computed by the script that writes the brief. The recorded rule for the byte delta is to calculate it from the exact strings.

## Verification

Checked: the lead recomputed from the file before sending one brief and while writing the next brief generator; the byte delta, once computed, was +9, not the +10 written. The input lists a pre-append assertion among the checks of the review that wrote the delta and does not say which slip it exposed. Not stated in the input: whether the earlier brief with the typed line number had already been sent, whether other figures were recomputed, whether the written byte delta was corrected, or whether the rule held in later runs.

## Transferable rule

> Compute every reported count, line number, or delta from the underlying file or exact strings before writing it; in a generated brief, insert values computed by the script that writes it.

## Recurrences

Occurrences: 9. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A cross-review brief typed eleven from a list; the count was nine fields and two notes with typographic quotes. The script comparison caught the fourth typed figure before sending. The generator now computes it; send no figure the script did not print.
- 2026-11-29 - A curator's working notes in a cross-review said 21 dispositions and a 12-record topic where the files give 20 and 9 listed entries. The input lists recounting from the files among the curator's own checks. Rule here: recount a figure from the files before it leaves working notes.
- 2026-11-29 - A draft verification record gave a typed fetch count. Checking its sentences against the work exposed the figure; it was computed before commit.
- 2026-11-29 - A lead reported a spot check as 17 quotations on 10 pages to the maintainer, in a brief and in notes; the script lists 16 on 9, printed no total, and the lines were counted by eye. Next brief: a typed 33 on 21 became the computed 32 on 20. Rule: a report copies the script's printed total.
- 2026-11-29 - In a brief generator, one figure in a three-item brief, a count of words, was typed rather than computed, and was wrong. Rule restated: every figure in a brief is computed, the small ones too.
- 2026-11-29 - In a cross-review, a note came to 302 characters by arithmetic and was shortened; the script measures 300. Rule here: measure by script, not by arithmetic.
- 2026-11-29 - The input counts this as the seventh time a figure was typed first: a generator for three cross-review briefs carried two typed figures. Proofreading found that one count was three, not two; the other figure was also typed rather than derived. The generator now computes both.
- 2026-11-29 - Three figures typed into a brief template were replaced by computed ones before the brief was sent; the input counts this as the sixth time a figure was typed first, and lists writing the brief generator among its checks.

## Related

[INC-0626](./INC-0626-a-landing-subject-was-written-from-the-lead-s-expectation-of.md) [INC-0198](./INC-0198-a-ledger-derived-from-a-token-range-went-stale-when-a-row-jo.md) [INC-0070](./INC-0070-two-reviewers-table-parsers-undercounted-rows-on-escaped-pip.md) [INC-0709](./INC-0709-counting-the-empty-field-after-a-final-newline-moved-an-inse.md) [INC-0704](./INC-0704-a-brief-named-the-edge-that-gives-a-story-its-new-prerequisi.md)
