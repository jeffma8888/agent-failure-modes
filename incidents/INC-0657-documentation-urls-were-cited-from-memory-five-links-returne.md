---
id: INC-0657
title: Documentation URLs were cited from memory: five links returned 404
date: 2026-11-25
classes: [false-green, delegation]
severity: medium
status: mitigated
topic: false-green/oracle-or-claim-written-from-memory
occurrences: 3
---

# INC-0657 - Documentation URLs were cited from memory: five links returned 404

**Catalog:** [root](../catalog/README.md) / [false-green](../catalog/false-green/README.md) / [A test oracle, locator or review claim came from memory, not source](../catalog/false-green/oracle-or-claim-written-from-memory.md)

**Cost:** Five dead links sat in research drafts and one revision brief; all were caught before publication by a citation audit or by an author who fetched before citing. Roughly one revision round of rework, not timed.

## Signature - how you recognise it

A cited URL has no fetch behind it in the current revision, and the link returns 404.

## What happened

Two rows from one research effort. An author cited four documentation URLs from memory, and a citation audit found that all four returned 404. A reviewer reconstructed a documentation URL from memory instead of copying one it had fetched, and the lead passed it to the author in a revision brief without fetching it; it returned 404, and the author found the live page through the documentation site's search.

## Root cause

URLs were produced from recall of how a documentation site is usually laid out, instead of being copied from a fetch made for this revision. Documentation sites reorganise paths, so recall drifts from the live site without any signal.

## Why it was hard to see

A reconstructed URL has the right host and a plausible path. Each hand-off from reviewer to lead to author added apparent confirmation without anyone loading the page, and a 404 appears only when someone follows the link.

## Fix

Every URL is fetched before it is cited or handed to a teammate, and the citation is copied from the page that loaded; quotes are copied from a fetch made in the revision that cites them. The citation audit fetches every cited link.

## Verification

Checked: the author's citation audit covered all 73 cited sources and the corrected links load. Not checked: whether quotes in earlier, already-closed documents still match their pages. Corrected 2026-11-29: this record first also counted two vendor quotes as no longer on their pages. A later review found one phrase on its page, and the other had been wording from the draft under review that a reviewer quoted in order to dispute it, so that claim was removed; the false absence claim is INC-0701.

## Transferable rule

> Fetch every URL before you cite it or hand it to anyone, and copy it from the page that loaded; quote only text from a fetch made in the revision that cites it. A remembered or reconstructed route is a guess, and so is wording from an earlier visit.

## Recurrences

Occurrences: 3. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A provider count quoted from a vendor page in the previous draft was no longer on the page when fetched again. Self-reported; taken from notes of the author's final message, which was not re-read. Rule restated: fetch again every page a changed line cites; remove or re-source a figure gone from it.
- 2026-11-29 - A reviewer's guessed URL returned 404 where the URL cited in the text returned 200; the reviewer reported it among its own learnings.

## Related

[INC-0206](./INC-0206-a-guessed-commit-id-was-sent-to-two-teammates.md) [INC-0642](./INC-0642-a-quote-check-passed-on-the-collector-s-own-annotations-beca.md) [INC-0701](./INC-0701-a-review-log-said-a-phrase-was-gone-even-though-the-current.md)
