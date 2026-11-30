---
id: INC-0725
title: An absence sentence searched on one section would have overstated a gap: pages it names carry hits outside its qualifier
date: 2026-11-29
classes: [detector-fail-open, spec-and-scope]
severity: low
status: mitigated
topic: detector-fail-open/coverage-and-controls-not-proven
occurrences: 1
---

# INC-0725 - An absence sentence searched on one section would have overstated a gap: pages it names carry hits outside its qualifier

**Catalog:** [root](../catalog/README.md) / [detector-fail-open](../catalog/detector-fail-open/README.md) / [The checker ran but its target coverage is unproven](../catalog/detector-fail-open/coverage-and-controls-not-proven.md)

**Cost:** Not stated in the input: a cost. The hits outside the qualifier were written into the first sentence, and the second sentence was not written.

## Signature - how you recognise it

An absence statement is scoped by a qualifier, and a search of the other pages the statement names, such as a product tier page or a plugin index, returns hits.

## What happened

Two sentences in two parts of one revision, handled by one rule. In the first, a search of a product's documentation pages alone would have overstated an absence: the product's tier page carries a heading about an audit trail, and its plugin index carries community plugins offering audit feeds and gate panels. The author searched every page the sentence names and wrote the hits that fall outside the sentence's qualifier into the sentence. In the second, an absence sentence about status labels was nearly written, and a search of the index found one labelled entry. The input lists, among the checks of that work, printing every hit before writing a count and checking each replacement against its page in both directions.

## Root cause

A search of the documentation pages alone would have missed pages the sentence names, and the sentence's qualifier leaves out the hits on those pages. The input does not say whether an earlier draft searched only the documentation pages.

## Why it was hard to see

The hits sat on pages of another kind than the documentation pages: a product tier page and a plugin index. The input does not say why a search would have stopped at the documentation pages.

## Fix

The hits outside the qualifier were written into the first sentence, and the second sentence was not written once the index search returned a labelled entry. Rule recorded: search every page an absence sentence names, and write into the sentence the hits its qualifier leaves out.

## Verification

Checked: every page the first sentence names was searched and the hits outside its qualifier are in the sentence; the index search behind the second sentence returned one labelled entry. Not stated in the input: which check caught which sentence, or whether other absence sentences of the same document were searched again.

## Transferable rule

> Search every page an absence sentence names, not only the documentation section, and write into the sentence the hits its qualifier leaves out; a qualifier that keeps the sentence true does not excuse leaving the hits unsaid.

## Related

[INC-0718](./INC-0718-a-search-behind-an-absence-statement-covered-fewer-pages-of.md) [INC-0717](./INC-0717-an-analysis-said-nobody-covers-a-combination-that-a-competit.md) [INC-0701](./INC-0701-a-review-log-said-a-phrase-was-gone-even-though-the-current.md)
