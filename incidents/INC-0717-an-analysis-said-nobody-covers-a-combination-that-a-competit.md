---
id: INC-0717
title: An analysis said nobody covers a combination that a competitor's pages document for a product in its own comparison table
date: 2026-11-29
classes: [spec-and-scope, false-green]
severity: medium
status: open
topic: spec-and-scope/claims-outrun-available-evidence
occurrences: 1
---

# INC-0717 - An analysis said nobody covers a combination that a competitor's pages document for a product in its own comparison table

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [Claims or instructions say more than the evidence supports](../catalog/spec-and-scope/claims-outrun-available-evidence.md)

**Cost:** The gap statement stood through two approved versions and three review rounds, and three downstream documents cite it. Not stated in the input: the time lost, or whether the citing documents were corrected.

## Signature - how you recognise it

An analysis lists a combination of properties as a gap that nobody covers, while its own comparison table records a product with one of those properties and that product's pages document the others.

## What happened

A document's analysis listed a self-hosted, cross-vendor, open control plane as a gap that nobody covers. The document's own comparison table recorded a competitor's team hub as self-hostable, and that vendor's pages document dispatch to several vendors' agents on customer machines under a permissive licence, in a package first published three months before the research. The claim survived two approved versions and three review rounds, and three downstream documents cite it. The input names the author, the reviewers of rounds one to three and the lead as involved. In a cross-model re-check of the third version, a fourth reviewer of another model found it by opening the competitor's product pages.

## Root cause

The input does not state the cause directly. Its rule calls a gap an inference from absence and asks that every statement that nobody covers something be tested against each row of the document's own comparison table; that table already recorded the competitor's hub as self-hostable.

## Why it was hard to see

A gap is an inference from absence. The document's table recorded the competitor's hub as self-hostable; the dispatch to several vendors' agents and the permissive licence are documented on that vendor's pages, which the reviewer who found it opened. Not stated in the input: why the statement survived three review rounds.

## Fix

Rule recorded: test every statement that nobody covers something against each row of the document's own comparison table, have the review brief ask for one counterexample search per gap, and, since a gap is an inference from absence, name the closest product and say what it lacks. Not stated in the input: whether the gap statement or the three citing documents were revised.

## Verification

Checked: in the cross-model re-check of the third version, a fourth reviewer found the error by opening the competitor's product pages. Not stated in the input: whether the statement was revised, whether the citing documents were updated, or whether a review brief has asked for the counterexample search since.

## Transferable rule

> Test every statement that nobody covers something against each row of the document's own comparison table, and make the review brief ask for one counterexample search per gap; a gap is an inference from absence, so name the closest product and say what it lacks.

## Related

[INC-0649](./INC-0649-repository-metadata-checks-missed-live-naming-collisions-hid.md) [INC-0668](./INC-0668-an-options-analysis-eliminated-alternatives-on-blocking-cons.md) [INC-0701](./INC-0701-a-review-log-said-a-phrase-was-gone-even-though-the-current.md) [INC-0718](./INC-0718-a-search-behind-an-absence-statement-covered-fewer-pages-of.md)
