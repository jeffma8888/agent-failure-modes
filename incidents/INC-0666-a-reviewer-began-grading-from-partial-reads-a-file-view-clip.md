---
id: INC-0666
title: A reviewer began grading from partial reads: a file view clipped in the middle and a criterion read only up to its waiver clause
date: 2026-11-26
classes: [observability, false-green]
severity: low
status: mitigated
topic: observability/missing-or-unverifiable-receipts
occurrences: 17
---

# INC-0666 - A reviewer began grading from partial reads: a file view clipped in the middle and a criterion read only up to its waiver clause

**Catalog:** [root](../catalog/README.md) / [observability](../catalog/observability/README.md) / [Missing evidence keeps findings unverified](../catalog/observability/missing-or-unverifiable-receipts.md)

**Cost:** No wrong finding reached an author; one clipped file re-read in ranges and two provisional grades redone inside the two reviews.

## Signature - how you recognise it

A file view shows an omission marker in the middle, or a grade is written for a criterion or section before its last clause and the requirement it cites have been read.

## What happened

Two document reviews on the same day each began from an incomplete read; this record covers both. In the first, the reviewer's file-view tool returned a file with about 15 KB elided from the middle, shown only by a characters-omitted marker, and the reviewer also classified an acceptance criterion before reading its trailing clause, which carried a waiver. In the second, a design reviewer marked a section clean before opening the requirement that the section claimed to satisfy. In all three cases the reviewer noticed before issuing findings, read the missing text and regraded.

## Root cause

A grade was formed from the part of the text already in view, and nothing forced a check that the view was complete: the tool clips with only a marker, and a criterion or section looks finished before its qualifier or its cited requirement is read.

## Why it was hard to see

A clipped view still begins and ends correctly, so it reads as the whole file unless the marker is noticed. A waiver at the end of a criterion and a requirement in another document both sit outside the lines that prompted the grade.

## Fix

Before grading, compare what was read with the file's size and re-read in ranges until nothing is omitted; grade a criterion only after its final clause; open every requirement a section claims to satisfy before writing clean.

## Verification

Each slip was caught by the reviewer in the same run (the omission marker, a re-read to the end of the line, a re-check of the cited requirement) and the grade was redone. Not checked: whether any other clipped read went unnoticed, or whether the rule prevents recurrence.

## Transferable rule

> Never grade from a partial read: if a view shows an omission marker or fewer bytes than the file holds, re-read in ranges until it is whole; read each criterion to its last clause, and open every requirement a section claims to satisfy, before writing a verdict on it.

## Recurrences

Occurrences: 17. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-27 - A loop's output was clipped by one line; a marker said it was showing 30 of 31 lines, and the curator caught it from the marker. Rule restated: re-run any command whose output shows a clip marker.
- 2026-11-27 - A review began from a full-file view that omitted text. Truncation markers exposed the gap; the follow-up rule required re-reading in ranges before relying on the view.
- 2026-11-29 - A curator's filtered command output had to be read from the raw log in ranges. Rule restated: read long output from the full log, not the filtered view.
- 2026-11-29 - A curator's first view of a review stopped at line 60 of 186 on a size limit, and a help listing was first read through a line cap. The input names the tool's truncation markers as a way the slips in that run were caught, without saying which slips. Read long files in ranges.
- 2026-11-29 - A duplicate check was again piped through a line limit that cut each ranked result after two or three candidates; the missing candidates showed it. One record was judged from the visible part of a page an output filter had clipped. Do not cap a ranked check below the candidates you must read.
- 2026-11-29 - A reviewer fed a tool result that the display had clipped to a JSON decoder, which failed on the incomplete payload. The parse error exposed it; the follow-up rule was to request only the fields needed so the whole response fits.
- 2026-11-29 - A reviewer's first search of a thread's history again returned a clipped copy of a brief. Not stated in the input: how the clipping was noticed, or any consequence.
- 2026-11-29 - A reviewer's first search of a thread's history returned a clipped copy of a brief. The exact wording was recovered from the stored transcript; the follow-up rule treats a brief recovered from search as clipped until its last line is seen.
- 2026-11-29 - A shell loop of searches was silently truncated, and the searches were redone in a script. The input does not say how the truncation was noticed.
- 2026-11-29 - In a cross-review, a combined page read returned an omission marker and was reopened in ranges. The input lists the marker among the curator's own checks.
- 2026-11-29 - In a cross-review, a search of the curator's own thread returned the relayed brief only in part, so the curator read the stored message. Rule here: a search hit is not proof that the whole message was read.
- 2026-11-29 - In a cross-review, one search was piped through a line cap, against the brief; its output was not used for a verdict. Not stated in the input: whether the search was rerun without the cap.
- 2026-11-29 - In a curation revision, one comparison was piped through a line cap and lost output. Self-reported. Rule here: do not pipe a comparison through a line cap.
- 2026-11-29 - In a curation run, one search was piped through a line limiter and several outputs were cut by column. The curator reports that no verdict depended on them. Not stated in the input: whether the full outputs were reopened.
- 2026-11-29 - In a curation run, two front-matter views were limited to nine lines, which could have hidden the line being looked for; the check was redone on the first 14 lines of every target. Rule here: do not cap a view below the lines it must show.
- 2026-11-29 - Reviewing another module, a curator ran one search that lost its middle output to the output filter. Not stated in the input: whether any verdict used the clipped output.

## Related

[INC-0515](./INC-0515-a-rulings-file-grew-past-what-a-reader-s-tool-returns-and-a.md)
