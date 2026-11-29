---
id: INC-0674
title: A comparison script only counted and printed its per-case failures and mismatches, which could never fail the run, and the audit report called them assertions
date: 2026-11-29
classes: [false-green, detector-fail-open]
severity: medium
status: mitigated
topic: false-green/step-failed-but-gate-passed
occurrences: 1
---

# INC-0674 - A comparison script only counted and printed its per-case failures and mismatches, which could never fail the run, and the audit report called them assertions

**Catalog:** [root](../catalog/README.md) / [false-green](../catalog/false-green/README.md) / [A gate verdict came from a wrapper, pipe, chain or last line](../catalog/false-green/step-failed-but-gate-passed.md)

**Cost:** One report revision to correct the evidence labels; the verdict did not change, because the recorded run showed zero check failures, zero output or tree mismatches and no reachable predicate mismatch.

## Signature - how you recognise it

A verifier collects per-case failures or mismatches into lists or counters and only prints the totals, so those results have no path to a nonzero exit even where a few hard asserts on other conditions can fail the run, while a report cites the zero exit or calls those per-case checks assertions.

## What happened

An audit ran a comparison script that hard-asserted three setup invariants: the record count, the arguments of each compared pair, and the number of combinations. Its 700 per-case checks, however, only appended failures to a list, and its byte-mismatch and predicate-grid mismatch lists were only counted and printed. Provided those asserts held and the script ran to completion, it exited zero whatever the lists contained. The audit report described the 700 per-case checks as assertions and cited the zero exit in support. A source review by a different model found that no per-case failure or listed mismatch could change the exit status. The recorded output showed zero check failures, zero output or tree mismatches and no reachable predicate mismatch, so the verdict stood, and the report relabeled those results as observed output rather than enforced assertions.

## Root cause

The script accumulated and printed its per-case results like a reporter but was cited like a gate: nothing turned an accumulated failure or mismatch into a nonzero exit, and the report treated a printed check as an enforced one.

## Why it was hard to see

On a clean run a reporter and an enforcing checker print the same output and return the same zero exit; they differ only when a counted failure or a reachable mismatch occurs, and the recorded run had none.

## Fix

The report was corrected to label those results as observed output, not enforced assertions. The script itself was not changed or mutation-tested in this incident.

## Verification

Checked: the source review confirmed that the per-case failure list and the two mismatch lists had no path to the exit status, which only the three setup asserts or an abnormal stop could make nonzero, and the recorded output showed zero check failures, zero output or tree mismatches and no reachable predicate mismatch. Not checked: the script was not repaired or run against a planted mismatch, so, provided its setup asserts pass and it completes normally, it would still exit zero on one.

## Transferable rule

> Make every verifier exit nonzero on any failure or mismatch, and prove it with a planted failure before citing its exit status; in a report, call a result an assertion only if a failing value would turn the run red, and label everything else as observed output.

## Related

[INC-0347](./INC-0347-a-final-print-in-a-wrapper-replaced-the-command-s-failure-wi.md) [INC-0620](./INC-0620-a-publish-gate-chain-ran-a-build-script-at-a-path-that-does.md) [INC-0120](./INC-0120-a-guard-control-asserted-only-exit-0-so-a-warn-and-pass-guar.md)
