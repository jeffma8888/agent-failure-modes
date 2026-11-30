---
id: INC-0686
title: A final edit made a reported check total stale
date: 2026-11-27
classes: [false-green, checkpoint]
severity: low
status: mitigated
topic: false-green/verified-a-different-target
occurrences: 4
---

# INC-0686 - A final edit made a reported check total stale

**Catalog:** [root](../catalog/README.md) / [false-green](../catalog/false-green/README.md) / [Verified a shortcut, a part or an old revision instead of what ships](../catalog/false-green/verified-a-different-target.md)

**Cost:** One reported total described an earlier draft, so the lead ran separate checks on the final file. In a separate case, a closer duplicate-search result surfaced only after validation.

## Signature - how you recognise it

A check runs on draft wording, and a later revision is reported or validated without rerunning it on the final text.

## What happened

A document author ran check scripts, then made one more edit and reported the scripts' earlier total. The author disclosed the extra edit, and the lead checked the final file independently. Separately, a curator ran a duplicate search on draft wording only; rerun on the final title and rule after validation, it returned a closer record.

## Root cause

The reported or validated version was not the version used as input to the earlier check.

## Why it was hard to see

The earlier output really did come from a check, so it can appear to verify the final text even though the check never saw it.

## Fix

Rerun checks on the final text after the last edit and before relying on their results in validation or reporting.

## Verification

The author disclosed the post-check edit and the lead ran separate checks on the final file. The later duplicate search on the final wording found a closer record. Neither account reports a subsequent run following the corrected timing.

## Transferable rule

> Rerun every reported check after the last edit and report only that run's output; output captured before any later write describes a different artifact, however small the edit.

## Recurrences

Occurrences: 4. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A draft log sentence stated how often a phrase occurs in a body while the same edit added handoff sentences quoting that phrase, so the count was false as it was written; a verifier caught one of two such counts and both were removed.
- 2026-11-29 - Handoff notes gave byte sizes for three briefs differing from the files on disk by 824 bytes each; listing the files before sending found it. Whether the files were regenerated or the note typed from an earlier listing is not established. Rule: re-measure; read the file in full before sending.
- 2026-11-29 - In a curation revision, duplicate checks ran on wording that had not been written yet. The curator reported rerunning them on the file after editing.

## Related

[INC-0284](./INC-0284-a-gate-result-counts-only-at-a-revision-the-gate-can-fetch-a.md) [INC-0254](./INC-0254-raw-evidence-was-deleted-with-the-scratch-area.md)
