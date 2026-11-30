---
id: INC-0707
title: A document comparison ran on missing or incorrectly keyed entries
date: 2026-11-29
classes: [identity-and-keying, detector-fail-open]
severity: low
status: mitigated
topic: identity-and-keying/key-is-a-proxy
occurrences: 1
---

# INC-0707 - A document comparison ran on missing or incorrectly keyed entries

**Catalog:** [root](../catalog/README.md) / [identity-and-keying](../catalog/identity-and-keying/README.md) / [A name, path string or digest stands in for the real identity, drifts](../catalog/identity-and-keying/key-is-a-proxy.md)

**Cost:** One parser omitted two requirements, and another reported mismatches that were not there. The input does not say how much time was spent.

## Signature - how you recognise it

One parser omits requirements in other priority forms; another reports mismatches with titles as its keys.

## What happened

The first run of a document recheck had two parser slips: the requirements parser dropped one conditional and one withdrawn entry, and the story parser keyed entries by title and reported false mismatches.

## Root cause

The requirements parser assumed a single priority syntax. The story parser keyed entries by title rather than source ID.

## Why it was hard to see

The input does not say why the parser assumptions went unnoticed before the first run.

## Fix

Compare the extracted key set with the source ID set before making other comparisons. The story comparison was rerun using the already verified parser.

## Verification

The source-to-matrix ID-set comparison exposed the omissions, and a rerun with the verified parser exposed the false mismatches. The input does not say whether the key-set assertion was added to the comparison script or whether the recheck was rerun with it in place.

## Transferable rule

> Key extracted entries by source ID and assert that the extracted and source ID sets are equal before comparing anything else.
