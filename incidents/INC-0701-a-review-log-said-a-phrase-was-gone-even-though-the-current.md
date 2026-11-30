---
id: INC-0701
title: A review log said a phrase was gone even though the current source page contained it
date: 2026-11-29
classes: [spec-and-scope, false-green]
severity: low
status: open
topic: spec-and-scope/claims-outrun-available-evidence
occurrences: 4
---

# INC-0701 - A review log said a phrase was gone even though the current source page contained it

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [Claims or instructions say more than the evidence supports](../catalog/spec-and-scope/claims-outrun-available-evidence.md)

**Cost:** The review log carried an incorrect absence statement; two reviewers found the phrase on the source page on different dates.

## Signature - how you recognise it

A log says text disappeared from a named page, but a search of the current page finds the disputed wording.

## What happened

A review-log entry stated that a phrase was gone from a vendor page. Two reviewers found the phrase on that page on different dates. The lead fetched the page again and found the quoted text.

## Root cause

The absence statement did not match the page as checked. The input does not say how the writer checked for the phrase before making the statement.

## Why it was hard to see

A statement that text is gone can look like the result of a complete read even when no such read is shown.

## Fix

The lead fetched the page again and found the phrase; the recorded prevention rule is to search the whole page before asserting absence.

## Verification

Checked: two reviews found the phrase on different dates and the lead confirmed it by re-fetching the page. Not reported: the original retrieval or search method, or whether the log was amended.

## Transferable rule

> Fetch and search the entire current source page before stating that particular text is absent.

## Recurrences

Occurrences: 4. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A curator's final message said no bytecode folder was left in a corpus's tools folder; the lead's listing shows that folder present, dated before the job and untouched. The input does not say how the sentence was written. Rule: say that nothing is left only from a listing taken at that moment.
- 2026-11-29 - A spot-check reported three phrases missing from a source page fetched with a 50 KB cap. The fetched size prompted a full fetch, which found all three before anything was written.
- 2026-11-29 - A third-round review said two cited pages lack a word and a sentence the document attributes to them; the author's fetch and the lead's full fetch (146 KB, 261 KB) found both. How the review read the pages is not recorded. Rule: state tool and bytes received; verify a premise before a fix.

## Related

[INC-0082](./INC-0082-an-absence-check-passed-vacuously-because-the-forbidden-text.md) [INC-0658](./INC-0658-facts-were-cited-to-a-neighbouring-page-that-does-not-state.md) [INC-0657](./INC-0657-documentation-urls-were-cited-from-memory-five-links-returne.md)
