---
id: INC-0718
title: A search behind an absence statement covered fewer pages of a section than the site's sitemap lists
date: 2026-11-29
classes: [detector-fail-open, spec-and-scope]
severity: low
status: open
topic: detector-fail-open/coverage-and-controls-not-proven
occurrences: 1
---

# INC-0718 - A search behind an absence statement covered fewer pages of a section than the site's sitemap lists

**Catalog:** [root](../catalog/README.md) / [detector-fail-open](../catalog/detector-fail-open/README.md) / [The checker ran but its target coverage is unproven](../catalog/detector-fail-open/coverage-and-controls-not-proven.md)

**Cost:** The absence statement still held when all 25 pages were searched, but one nested page shows an example, an agent reviewing a pull request and posting its findings, that the document's overlap sentence does not name. Not stated in the input: whether that sentence was changed, or what the re-check cost.

## Signature - how you recognise it

An absence statement names the pages it searched, and the site's sitemap or full navigation lists more pages in that section than the statement searched.

## What happened

In part of a document's fourth version, the author stated that three items are not documented on a vendor's pages and named the set searched: the product page, the 15 documentation pages of that section and one more page. The site's sitemap lists 25 pages in that section. The lead listed the section's pages from the sitemap, compared the count with the count in the document, fetched all 25 pages and repeated the searches. The five terms with no hits still had none, so the statement holds, but one nested page shows an example in which an agent reviews a pull request and posts its findings, which the document's overlap sentence does not name.

## Root cause

The searched set held fewer of the section's pages than the sitemap lists. The input does not establish how the author built that set; its rule asks for the list of pages to come from the sitemap or the full navigation rather than from the links on one page, and for the count searched to be stated against the count that exist.

## Why it was hard to see

Not stated in the input: why the searched set looked complete to its author. The absence statement itself held over all 25 pages; what the full search added was an example on a nested page that the overlap sentence does not name.

## Fix

The lead listed the section's pages from the sitemap, fetched all 25 and repeated the searches. Rule recorded: before saying a product does not document something, take the list of pages from the site's sitemap or full navigation, not from the links on one page, and state the count searched against the count that exist. Not stated in the input: whether the overlap sentence was revised.

## Verification

Checked by the lead: the section's pages listed from the sitemap (25), that count compared with the count in the document, and the searches repeated over all 25 pages, which found no hits for the five terms and one nested page with an example the overlap sentence does not name. Not stated in the input: whether the overlap sentence was revised.

## Transferable rule

> Before saying a product does not document something, take the list of its pages from the site's sitemap or full navigation, not from the links on one page, and state the number of pages searched against the number that exist.

## Related

[INC-0701](./INC-0701-a-review-log-said-a-phrase-was-gone-even-though-the-current.md) [INC-0082](./INC-0082-an-absence-check-passed-vacuously-because-the-forbidden-text.md) [INC-0675](./INC-0675-a-leak-scanner-reported-clean-after-an-option-was-mistaken-f.md) [INC-0717](./INC-0717-an-analysis-said-nobody-covers-a-combination-that-a-competit.md)
