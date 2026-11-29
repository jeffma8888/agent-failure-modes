---
id: INC-0198
title: A ledger derived from a token range went stale when a row joined the range
date: 2026-10-30
classes: [spec-and-scope, false-green]
severity: medium
status: fixed
topic: spec-and-scope/records-drift-or-lose-provenance
occurrences: 3
---

# INC-0198 - A ledger derived from a token range went stale when a row joined the range

**Catalog:** [root](../catalog/README.md) / [spec-and-scope](../catalog/spec-and-scope/README.md) / [A cited baseline, count, line, or digest no longer matches its source](../catalog/spec-and-scope/records-drift-or-lose-provenance.md)

**Cost:** Minor: caught before it shipped.

## Signature - how you recognise it

The ledger no longer matched the plan.

## What happened

A staging ledger derived from a token range went stale whenever a row joined that range.

## Root cause

A staging ledger derived from a token range went stale whenever a row joined that range.

## Why it was hard to see

The derivation was done once and then trusted.

## Fix

Regenerate it from the current plan at each revision and state the derived count

## Verification

Checked by the person who reported it. Not checked: whether the new rule prevents recurrence.

## Transferable rule

> Regenerate a ledger derived from a range at each revision and state the derived count

## Recurrences

Occurrences: 3. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-19 - Hand-typed incident and class counts in a public repository description went stale as the corpus grew. A human noticed; tools/sync_repo_meta.py now generates the description from the corpus and the push checklist requires it. Cost: stale metadata and correction; no time estimate.
  - https://github.com/jeffma8888/agent-failure-modes - the repository description was the stale derived summary; tools/sync_repo_meta.py and AGENTS.md record the generating tool and push checklist.
- 2026-11-27 - A traceability table and the per-item trace column represented the same mapping but disagreed in about twenty places. A consistency script exposed the divergence; compare the mappings mechanically or generate one from the other.

## Related

[INC-0183](./INC-0183-sibling-fixture-factories-lacked-the-metadata-that-makes-a-c.md)
