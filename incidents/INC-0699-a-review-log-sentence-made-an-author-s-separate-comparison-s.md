---
id: INC-0699
title: A review-log sentence made an author's separate comparison sound like checker output
date: 2026-11-29
classes: [false-green, observability]
severity: low
status: open
topic: false-green/proxy-artifact-cited-as-evidence
occurrences: 1
---

# INC-0699 - A review-log sentence made an author's separate comparison sound like checker output

**Catalog:** [root](../catalog/README.md) / [false-green](../catalog/false-green/README.md) / [An artifact that looks like evidence was cited but proves no fact](../catalog/false-green/proxy-artifact-cited-as-evidence.md)

**Cost:** One review-log sentence obscured the source of a result until the author caught the ambiguity on rereading.

## Signature - how you recognise it

A note makes a result sound like tool output even though a separate comparison produced it.

## What happened

As first written, a review-log sentence read as though the checker had printed a result that actually came from a separate comparison by the author. The author caught the ambiguity by rereading the note against the review text and the tool's actual output.

## Root cause

The note did not clearly separate the checker's output from the author's comparison.

## Why it was hard to see

A result can be correct while wording makes it look as if a different step produced it.

## Fix

The author reread the note against the review text and tool output and recorded the rule to attribute results to the steps that produced them.

## Verification

Checked: the author compared the log sentence with the review text and actual checker output and identified the ambiguous attribution. Not reported: the revised wording or a second reader's check.

## Transferable rule

> Name the step that produced each reported result, and reread the note against the actual tool output to separate what the tool printed from what you derived independently.

## Related

[INC-0674](./INC-0674-a-comparison-script-only-counted-and-printed-its-per-case-fa.md)
