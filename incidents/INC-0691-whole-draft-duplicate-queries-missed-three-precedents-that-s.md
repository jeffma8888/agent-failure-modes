---
id: INC-0691
title: Whole-draft duplicate queries missed three precedents that shorter symptom queries and bounded reads found
date: 2026-11-27
classes: [detector-fail-open]
severity: low
status: mitigated
topic: detector-fail-open/coverage-and-controls-not-proven
occurrences: 2
---

# INC-0691 - Whole-draft duplicate queries missed three precedents that shorter symptom queries and bounded reads found

**Catalog:** [root](../catalog/README.md) / [detector-fail-open](../catalog/detector-fail-open/README.md) / [The checker ran but its target coverage is unproven](../catalog/detector-fail-open/coverage-and-controls-not-proven.md)

**Cost:** Three unnecessary new records were nearly drafted before the direct precedents were found.

## Signature - how you recognise it

Whole-draft duplicate queries produce noisy hits; short queries about the mechanism and targeted catalog reads identify closer precedents.

## What happened

A curator searched for duplicates using the whole draft of each record. The results were noisy and missed three direct precedents, so three unnecessary new records were nearly drafted. Short symptom queries and bounded reads of the catalog found the precedents.

## Root cause

Searching on the whole draft did not isolate the mechanism; the symptom-specific searches and bounded reads recovered precedents that those queries missed.

## Why it was hard to see

Whole-draft queries can return plenty of hits without returning the particular precedents a curator needs to read.

## Fix

The curator used short symptom queries and bounded catalog reads to find the three precedents.

## Verification

Checked: short symptom queries and bounded catalog reads found the three direct precedents missed by the whole-draft queries. Not reported: whether other drafts were tested with both approaches.

## Transferable rule

> Search for duplicates once per mechanism using short symptom wording rather than the whole draft, and read the plausible catalog matches before deciding that no precedent exists.

## Recurrences

Occurrences: 2. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A curator's whole-phrase duplicate searches returned off-topic candidates, and short symptom searches found the neighbouring records. Rule restated: search duplicates by short symptom phrases as well as by the whole title.

## Related

[INC-0676](./INC-0676-topic-grouping-was-mistaken-for-evidence-that-neighbouring-i.md)
