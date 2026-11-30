---
id: INC-0714
title: Drafts and citations were written without the reads they depended on
date: 2026-11-29
classes: [spec-and-scope, false-green]
severity: low
status: open
topic: spec-and-scope/claims-outrun-available-evidence
occurrences: 5
---

# INC-0714 - Drafts and citations were written without the reads they depended on

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [Claims or instructions say more than the evidence supports](../catalog/spec-and-scope/claims-outrun-available-evidence.md)

**Cost:** One citation was written before the page was read; five related-record IDs had been seen only as rule lines, and one review listed topic files as read when only some of their records had been read. Not stated in the input: any downstream consequence.

## Signature - how you recognise it

A draft cites a record, or an evidence cell lists a file as read, when its author has seen only a search-result line, a rule line, or some of the records in the file.

## What happened

Seen in the runs of two curators working in the same batch; this record covers both. The first curator, while drafting, cited one existing record from a search-result line before its page was read, and read the candidate records only after its drafts existed. Reviewing another module, the same curator at first listed topic files as read in its evidence cells when only some of the records in them had been read. The second curator had seen five of its related-record ids only as rule lines, not as pages.

## Root cause

Drafting preceded the candidate reads, and one citation preceded reading the record's page. The review's evidence cells listed topic files after only some of their records had been read. Five related-record IDs had been seen as rule summaries, not as pages.

## Why it was hard to see

One citation came from a search-result line, five related IDs had been seen only as rule lines, and the review's evidence cells listed topic files after only some of their records had been read. The input does not say why the curators wrote before completing those reads.

## Fix

The curators caught the slips in their own re-reads. The recorded rules are to read candidates before drafting, open pages before citing them or listing the records as related, and only write an evidence cell after completing the read it claims. The input does not say whether the five related-record pages were subsequently opened, or whether or how the evidence cells and related list were corrected.

## Verification

Checked: the first curator caught the slips on its own re-reads; the second re-read each draft against its source before finishing. Not stated in the input: whether a full page or topic-file read exposed any further error in a citation, evidence cell or draft, or whether a second reader checked the final text.

## Transferable rule

> Read the candidate records before drafting, open a record's page before citing it or listing it as related, and complete the reads an evidence cell claims before writing it; search results and rule summaries are not the page.

## Recurrences

Occurrences: 5. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A curator read one record it had filed against only just before reporting. The input lists a module re-read and a last duplicate check; it does not identify the detecting check or report a consequence. Rule: read the record before filing against it.
- 2026-11-29 - A verification draft said every quotation result had been read when 16 had not. Checking the sentences against the work exposed the claim; the outstanding results were read before commit.
- 2026-11-29 - In a cross-review, a curator's ruling on one disposition changed after it read the full page of the alternative record; the rule lines alone pointed the other way. Rule here: read the full page of the alternative record before ruling on a disposition.
- 2026-11-29 - One source entry was merged into a new record and then split out again when a curator's last duplicate check surfaced an existing record with the same mechanism. Rule: run the duplicate check before deciding a merge.

## Related

[INC-0691](./INC-0691-whole-draft-duplicate-queries-missed-three-precedents-that-s.md) [INC-0658](./INC-0658-facts-were-cited-to-a-neighbouring-page-that-does-not-state.md) [INC-0666](./INC-0666-a-reviewer-began-grading-from-partial-reads-a-file-view-clip.md)
