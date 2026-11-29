---
id: INC-0689
title: A checker silently evaluated only the first occurrence of a repeated option
date: 2026-11-29
classes: [tooling-paths, false-green]
severity: medium
status: fixed
topic: tooling-paths/argument-read-as-other-kind
occurrences: 1
---

# INC-0689 - A checker silently evaluated only the first occurrence of a repeated option

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [A helper or runner reads your argument as a different kind or name](../catalog/tooling-paths/argument-read-as-other-kind.md)

**Cost:** A batched invocation returned one answer for several dependency queries. The caller reran the checker once per item; no incorrect sign-off was reported.

## Signature - how you recognise it

The same command-line option is supplied with several argument groups; the tool appears to finish normally but emits a result for only the first group.

## What happened

A document author passed several reachability queries to a dependency checker by repeating the same option. The checker ran the first query and silently ignored the rest. The caller spotted the single answer, consulted the usage text, and reran the queries separately.

## Root cause

The checker handled only the first occurrence and did not validate that all supplied groups were consumed or that repetition was unsupported.

## Why it was hard to see

The first answer was legitimate. A reader who looks at its result rather than matching results to requests can mistake a partial run for complete verification.

## Fix

The checker now evaluates every supplied group and refuses unknown identifiers. For options that cannot repeat, reject a second occurrence explicitly; test a repeated invocation with distinct groups and reconcile the result for each group.

## Verification

The caller counted the original results and reran one query per item. The source reports the checker change, but does not describe a post-fix run with repeated options or an unknown identifier.

## Transferable rule

> Evaluate and identify every supplied instance of a repeatable option, or reject repetition explicitly; verify that each requested group has a corresponding result.

## Related

[INC-0675](./INC-0675-a-leak-scanner-reported-clean-after-an-option-was-mistaken-f.md) [INC-0505](./INC-0505-a-run-command-silently-dropped-a-named-option-and-three-test.md) [INC-0372](./INC-0372-a-test-run-s-command-line-exclusion-flag-did-not-take-effect.md)
