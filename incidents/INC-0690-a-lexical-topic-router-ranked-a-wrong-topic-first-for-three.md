---
id: INC-0690
title: A lexical topic router ranked a wrong topic first for three records because it matched incidental words, not the mechanism
date: 2026-11-27
classes: [detector-fail-open, spec-and-scope]
severity: low
status: mitigated
topic: detector-fail-open/wrong-parser-or-pattern
occurrences: 1
---

# INC-0690 - A lexical topic router ranked a wrong topic first for three records because it matched incidental words, not the mechanism

**Catalog:** [root](../catalog/README.md) / [detector-fail-open](../catalog/detector-fail-open/README.md) / [A parser or pattern reads the wrong evidence](../catalog/detector-fail-open/wrong-parser-or-pattern.md)

**Cost:** Three wrong first-ranked topics, each caught by reading the topic's description before accepting it.

## Signature - how you recognise it

A router's first-ranked topic shares a word with the record (a word such as label, memory or fix), but the topic's go-here-if line describes a different mechanism.

## What happened

A curator used a lexical router to suggest topics for records. Three top recommendations were wrong: the hits matched words such as label, memory and fix rather than the records' mechanisms. The curator found the mismatches by reading the topic descriptions before accepting an assignment.

## Root cause

In the three wrong recommendations, words incidental to a record matched a topic whose admission criterion described a different mechanism.

## Why it was hard to see

A ranked list reads like a ruling, and the first topic really does contain the record's words, so the choice looks sound until the topic's own description is opened.

## Fix

Rule adopted: the router's top hit is a candidate; read the topic's own go-here-if line before using it.

## Verification

Checked: for the three records the curator read the topic descriptions before accepting a topic. Not stated in the input: any change to the router, or a re-check of records where the first-ranked topic was accepted because words and mechanism appeared to agree.

## Transferable rule

> Treat a lexical router's first hit as a candidate: read the topic's admission criterion and compare it with the record's mechanism before assigning the topic.

## Related

[INC-0676](./INC-0676-topic-grouping-was-mistaken-for-evidence-that-neighbouring-i.md)
