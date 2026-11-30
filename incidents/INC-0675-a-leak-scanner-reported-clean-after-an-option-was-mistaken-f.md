---
id: INC-0675
title: A leak scanner reported clean after an option was mistaken for a nonexistent scan root
date: 2026-11-19
classes: [detector-fail-open, false-green, tooling-paths]
severity: medium
status: fixed
topic: detector-fail-open/coverage-and-controls-not-proven
occurrences: 4
---

# INC-0675 - A leak scanner reported clean after an option was mistaken for a nonexistent scan root

**Catalog:** [root](../catalog/README.md) / [detector-fail-open](../catalog/detector-fail-open/README.md) / [The checker ran but its target coverage is unproven](../catalog/detector-fail-open/coverage-and-controls-not-proven.md)

**Cost:** Safety gates passed without scanning; revalidation was needed. No leak shipped, and no time estimate was supplied.

## Signature - how you recognise it

A scanner exits zero and reports clean for a nonexistent root after examining zero files and loading zero private rules.

## What happened

A recorded runbook invoked the leak scanner as leakscan.py --repo . although the first positional argument is the scan root. The scanner treated --repo as a literal directory name. That directory did not exist, so it walked nothing, loaded zero private rules from that root, printed clean: no banned tokens under --repo, and exited zero. Gates using that invocation passed without scanning. On 2026-11-19, re-running with the positional root exposed the mistake; every tracked file scanned with all 17 rules was clean, so no leak shipped.

## Root cause

The scanner took the first argument as a path without rejecting unknown options, a missing root or a scan that examined zero files. Private-rule loading used that same wrong root, compounding the false green.

## Why it was hard to see

A clean message and exit zero looked like a completed safety gate; neither proved that any intended file was examined or that the private rules loaded.

## Fix

Invoke the scanner with the positional root and revalidate the publishable tree with the full rule set. The scanner now fails closed: an unknown flag, an extra positional, a missing or non-directory root, a failed self-test, a scan that read zero files, an unreadable listed file, a present but broken private list, or a missing git inside a work tree exits 2 and never prints clean. It scans what git would publish now (index blob and working copy of every tracked file, untracked files not ignored, path names, symlinks as target strings), and its summary states the file count, the mode and the public and private rule counts. History is not scanned, and the summary says so.

## Verification

Reported: the positional-root rerun on 2026-11-19 caught the invocation error, and every tracked file was clean under all 17 rules in the maintainer's checkout. Two cross-model reviews of the hardened scanner then found further false cleans before it shipped (publishable files exempted by name or folder, symlink blobs, unreadable files, broken private lists, a missing git, a file replacing a submodule); each is now a test in tests/test_leakscan.py that fails on the earlier scanner. Not checked: whether the recorded runbook text was corrected everywhere it was copied, whether any caller treats exit 2 as success, and history, which the scanner does not scan.

## Transferable rule

> Reject unknown flags, nonexistent scan roots and zero-file scans; report the examined file count and loaded rule count before accepting a clean safety gate.

## Recurrences

Occurrences: 4. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-27 - A pre-commit scan reported no hits after reading an empty diff even though three paths had changed. The preceding diff summary exposed the zero coverage; the follow-up rule required an input count before trusting a clean scan.
- 2026-11-29 - A quotation check reported a miss when the raw file containing the quotation was outside the checked page set. The lead read the failure and did not send it to the author as a defect.
- 2026-11-29 - Given file names that do not exist, a lead's quotation checker printed a note for each missing file and continued, and reported three quotations as not found. Rule restated: a missing input stops a checker; it does not print a note and continue.

## Provenance

Where this was observed, so the claim is checkable rather than anecdotal:

- https://github.com/jeffma8888/agent-failure-modes/commit/89bf980 - the scanner rejects unknown flags, a missing root and a zero-file scan, and scans what git would publish.
- https://github.com/jeffma8888/agent-failure-modes/commit/7105b7f - every publishable blob is scanned (no name or folder exemptions, symlink targets, path names); an unreadable file or a broken private list exits 2.
- https://github.com/jeffma8888/agent-failure-modes/commit/a84b421 - a default scan without git inside a work tree exits 2, and a file replacing a submodule is scanned.

## Related

[INC-0140](./INC-0140-a-known-red-was-listed-before-checking-the-scan-roots-of-the.md) [INC-0292](./INC-0292-a-snapshot-recorder-that-finished-was-taken-as-proof-it-had.md) [INC-0479](./INC-0479-a-leak-scanner-that-walked-the-working-directory-reported-an.md)
