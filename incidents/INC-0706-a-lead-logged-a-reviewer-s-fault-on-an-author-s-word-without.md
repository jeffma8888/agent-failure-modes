---
id: INC-0706
title: A lead logged a reviewer's fault on an author's word without opening the review or the page, and a public record repeated the false claim
date: 2026-11-29
classes: [spec-and-scope, delegation]
severity: medium
status: mitigated
topic: spec-and-scope/claims-outrun-available-evidence
occurrences: 1
---

# INC-0706 - A lead logged a reviewer's fault on an author's word without opening the review or the page, and a public record repeated the false claim

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [Claims or instructions say more than the evidence supports](../catalog/spec-and-scope/claims-outrun-available-evidence.md)

**Cost:** The entry blamed the wrong role, and a public failure-mode record built from it carried the false claim for four days. The input does not state a time cost.

## Signature - how you recognise it

A log entry that names who erred rests on another teammate's report, and the artifact the claim is about, such as the review or the page, was not opened.

## What happened

A lead's learnings entry said a reviewer had quoted two vendor phrases that were no longer on the live pages. The lead wrote it from the author's report without opening the review or the page. One phrase is on its page, and three later fetches found it, so the author's absence claim was the error; the other was wording from the draft itself, which the reviewer had quoted in order to dispute it. The entry blamed the wrong role, and a public failure-mode record built from it carried the false claim for four days. A curator comparing a later entry with the public record caught it; the lead then read the review's two findings and the author's log entry.

## Root cause

An entry naming who erred was written on one teammate's word about another, and the artifact the claim was about was not opened, so the entry blamed the wrong role.

## Why it was hard to see

The report the entry rested on came from the author, whose absence claim was itself the error, and the second phrase was the draft's own wording, which the reviewer had quoted in order to dispute it. Not stated in the input: why the lead did not open the review or the page.

## Fix

Rule adopted: before logging one teammate's fault on another teammate's word, open the artifact the claim is about; an entry that names who erred needs the same evidence as a finding. The public record was corrected on 2026-11-29 with a dated note, and the original entry now points to that correction.

## Verification

Checked: three later fetches found one phrase on its page, and the lead read the review's two findings and the author's log entry. Both corrections were made on 2026-11-29: the public record's false claim was removed with a dated note, and the original learnings entry now points to that correction.

## Transferable rule

> Before logging one teammate's fault on another teammate's word, open the artifact the claim is about, such as the review or the page; an entry that names who erred needs the same evidence as a finding.

## Related

[INC-0657](./INC-0657-documentation-urls-were-cited-from-memory-five-links-returne.md) [INC-0701](./INC-0701-a-review-log-said-a-phrase-was-gone-even-though-the-current.md)
