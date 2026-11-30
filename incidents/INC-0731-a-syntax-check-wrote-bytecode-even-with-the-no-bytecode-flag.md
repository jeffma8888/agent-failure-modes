---
id: INC-0731
title: A syntax check wrote bytecode even with the no-bytecode flag set
date: 2026-11-29
classes: [tooling-paths]
severity: low
status: open
topic: tooling-paths/tool-defaults-not-target
occurrences: 1
---

# INC-0731 - A syntax check wrote bytecode even with the no-bytecode flag set

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [The tool's own resolution or defaults, not the target, caused it](../catalog/tooling-paths/tool-defaults-not-target.md)

**Cost:** One bytecode directory appeared in a scratch folder shared by three curators and was removed at once.

## Signature - how you recognise it

A syntax-only check invokes the interpreter's compile module and creates a bytecode directory despite the no-bytecode flag.

## What happened

The lead used the interpreter's compile module for a syntax check. The same command printed a directory count that exposed a new bytecode directory in shared scratch space. The directory was removed immediately.

## Root cause

The check explicitly invoked compilation; the flag does not stop a command whose purpose is to write bytecode.

## Why it was hard to see

The no-bytecode flag was already set, but the syntax check was invoking the compiler directly.

## Fix

The directory was removed. The recorded rule is to parse rather than compile for a syntax-only check.

## Verification

Checked: the directory count exposed the bytecode and the directory was removed. Not stated in the input: whether the syntax check was rerun with a parser.

## Transferable rule

> Check syntax by parsing the source, not by running a bytecode-writing compile module; the no-bytecode flag does not prevent explicit compilation.

## Related

[INC-0712](./INC-0712-import-based-validation-left-bytecode-in-a-shared-scratch-fo.md) [INC-0369](./INC-0369-a-bare-syntax-check-resolved-to-a-different-runtime-that-ign.md)
