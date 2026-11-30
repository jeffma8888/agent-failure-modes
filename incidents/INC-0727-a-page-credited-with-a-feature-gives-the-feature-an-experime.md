---
id: INC-0727
title: A page credited with a feature gives the feature an experimental status, which a replacement and two applied gap sentences leave out
date: 2026-11-29
classes: [spec-and-scope]
severity: low
status: open
topic: spec-and-scope/records-drift-or-lose-provenance
occurrences: 1
---

# INC-0727 - A page credited with a feature gives the feature an experimental status, which a replacement and two applied gap sentences leave out

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [A cited baseline, count, line, or digest no longer matches its source](../catalog/spec-and-scope/records-drift-or-lose-provenance.md)

**Cost:** A replacement sentence and two applied gap sentences stood without the status, and the finding was passed to the author for the next part. The input does not state a further cost.

## Signature - how you recognise it

A statement credits a page with a feature, and the page qualifies the feature, for example as experimental with its controls temporarily unavailable, while the statement leaves the qualification out.

## What happened

A lead read the hits behind an author's question rather than their count, and found that the page credited for one product's task gates says the feature is enabled under an experimental settings section, that its experimental panel and switch are temporarily unavailable, and that the command-line tool is registered under the same section. Neither the reviewer's replacement sentence nor the two applied gap sentences say so; the author's log row notes the first of those facts. The finding was passed to the author for the next part.

## Root cause

The page was credited with the feature from the hit alone, and what the page says about the feature's status was not carried into the sentences that cite it.

## Why it was hard to see

The page does carry the feature, so a search for it returns a hit, and the status sits in the settings section around the hit, which a count of hits does not show.

## Fix

The finding was passed to the author for the next part. Rule recorded: when a page is credited with a feature, read what the page says about the feature's status.

## Verification

Checked: the hits behind the question were read in context, and the reviewer's replacement and the two applied gap sentences were compared with what the page says. Not stated in the input: whether those sentences were corrected in the next part.

## Transferable rule

> When a page is credited with a feature, read what that page says about the feature's status and carry that status into every sentence that cites the page.

## Related

[INC-0658](./INC-0658-facts-were-cited-to-a-neighbouring-page-that-does-not-state.md) [INC-0648](./INC-0648-a-current-project-thesis-relied-on-a-shutdown-report-that-ha.md)
