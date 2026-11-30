---
id: INC-0127
title: A document already at its hard size cap had no room for the next transcription, so the cap was met only after editing
date: 2026-10-30
classes: [spec-and-scope, observability]
severity: medium
status: fixed
topic: spec-and-scope/requirements-and-limits-collide
occurrences: 13
---

# INC-0127 - A document already at its hard size cap had no room for the next transcription, so the cap was met only after editing

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [Requirements, units, or hard limits cannot hold together](../catalog/spec-and-scope/requirements-and-limits-collide.md)

**Cost:** Minor: caught in review, an audit or an engineer check before it shipped.

## Signature - how you recognise it

An edit is made first and the size cap is discovered afterward.

## What happened

A document sat 132 bytes under a hard size cap, so the next transcription had to start by moving history out. The cap was not budgeted before editing.

## Root cause

The size limit was checked after the edit rather than planned.

## Why it was hard to see

The document looks fine until the first addition exceeds the cap.

## Fix

Budget the cap before editing and move history out first.

## Verification

Checked by the reviewer, engineer or lead who reported it. Not checked: whether the new rule prevents recurrence.

## Transferable rule

> Plan against a hard cap before the edit, not after.

## Recurrences

Occurrences: 13. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-26 - A design document's first five sections used 69 KB of a 70 KB cap before the tail sections existed, forcing about 6 KB of trims over 70 exact-match edits; the skeleton had no per-section byte budget. A template check left to the end also found six sections missing a required table.
- 2026-11-27 - A set of thirteen revisions consumed about 5,500 of the 5,548 bytes remaining under a document cap. Repeated byte counts showed that prose had to be trimmed five times during the work instead of budgeting trims first.
- 2026-11-27 - Three sections exceeded byte allowances set in a capped document outline. A fill helper exposed the overruns; the follow-up rule required measuring each completed section against its allowance.
- 2026-11-29 - A candidate status line for a byte-capped notes file was 25 bytes over the cap; the assertion before the write stopped it. The input marks it as a repeat of two earlier cases.
- 2026-11-29 - A curator's recurrence note written unmeasured came out at 304 characters, over its limit, and three replacement drafts were also over (302, 316, 303). After the first, the edit script was changed to measure in a first pass and write only if everything fits.
- 2026-11-29 - A new status line for a byte-capped document was written without measuring it against the cap first. A budget assertion placed before the first write stopped the script, 11 bytes over; one retry. Rule: measure any text bound for a capped document before writing it.
- 2026-11-29 - A status line for a byte-capped notes file was again written without measuring it first. The budget assertion stopped the script 13 bytes over the cap before any write; one retry. The assert-before-first-write rule held; measure capped text before writing it.
- 2026-11-29 - For the third time, a status line for a byte-capped notes file was drafted without measuring it. It looked shorter but was two bytes over; the assertion before the first write stopped it, and the retry measured first. Rule: print the size against the cap in a first pass and write only in a second.
- 2026-11-29 - In a cross-review, two drafted notes measured over a 300-character limit, at 316 and 321. The input lists the curator's own measuring among its checks. Rule: measure a note when writing it.
- 2026-11-29 - In a cross-review, two drafted texts were over their limits, 304 of 300 characters and 127 of 126, and were shortened before writing. The input lists measuring among the curator's own checks.
- 2026-11-29 - One of a curator's recurrence notes was 304 characters against a limit of 300. The input lists the validator among the curator's checks, without saying which slip it exposed. Rule: measure a note's length when writing it.
- 2026-11-29 - Seven of a curator's recurrence notes were over the 300-character limit in the first draft and were trimmed in three passes; in the last pass a one-word addition pushed a note to 301, and re-measuring after that edit caught it. Rule here: measure after every edit, including a one-word one.
