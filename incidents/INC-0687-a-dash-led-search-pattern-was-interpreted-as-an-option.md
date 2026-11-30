---
id: INC-0687
title: A dash-led search pattern was interpreted as an option
date: 2026-11-27
classes: [tooling-paths]
severity: low
status: mitigated
topic: tooling-paths/argument-read-as-other-kind
occurrences: 2
---

# INC-0687 - A dash-led search pattern was interpreted as an option

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [A helper or runner reads your argument as a different kind or name](../catalog/tooling-paths/argument-read-as-other-kind.md)

**Cost:** One verification pipeline broke; the author had to confirm the changed fragments individually.

## Signature - how you recognise it

A search fails with an option error only when the text being searched for starts with a hyphen.

## What happened

A document check passed a pattern beginning with a hyphen in the command's positional pattern slot. The search tool parsed the pattern as an option, so the pipeline broke before producing the expected check result.

## Root cause

The invocation left the option parser to infer the role of a token whose leading character also introduces switches.

## Why it was hard to see

The same argument layout works for ordinary patterns, and shell quoting preserves the token without changing how the receiving program classifies it.

## Fix

Pass the pattern as the value of the tool's explicit pattern option and treat invocation errors separately from a valid search with no matches.

## Verification

The search error was visible and the edited fragments were counted individually. The source did not report a successful rerun of the original pipeline.

## Transferable rule

> Pass dash-led search patterns via the search tool's explicit pattern option; treat an option error as a failed check, not as zero matches.

## Recurrences

Occurrences: 2. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A review search treated a dash-led query as an option. The command stopped and did not reach the output file; pass the query through the explicit pattern flag.

## Related

[INC-0518](./INC-0518-a-landing-tool-read-a-bare-file-name-as-a-test-root-name-so.md)
