---
id: INC-0673
title: A bare interpreter name resolved to a package-manager shim that built an environment and installed packages during a read-only one-liner
date: 2026-11-29
classes: [tooling-paths, ipc-and-env]
severity: medium
status: mitigated
topic: tooling-paths/tool-defaults-not-target
occurrences: 1
---

# INC-0673 - A bare interpreter name resolved to a package-manager shim that built an environment and installed packages during a read-only one-liner

**Catalog:** [root](../catalog/README.md) / [tooling-paths](../catalog/tooling-paths/README.md) / [The tool's own resolution or defaults, not the target, caused it](../catalog/tooling-paths/tool-defaults-not-target.md)

**Cost:** A virtual environment with 20 installed packages appeared inside a project archive copy and was removed the same session; whether the install used the network or changed a shared package cache is unknown.

## Signature - how you recognise it

A step meant only to read files leaves a new environment directory or installed packages in the working tree, and the bare interpreter name on the path turns out to be a package-manager shim.

## What happened

An auditor agent checking a project archive copy ran a one-line byte count with the bare default interpreter command. On that host the name resolved to a package-manager shim; because the working directory was inside the project, the shim created a virtual environment there and installed 20 packages. The auditor's own before-and-after tree comparison caught the new files. The scratch environment was deleted, the archive was re-verified identical to a fresh export of the same commit, and the real repository had not been touched. Later validation used the original explicit interpreter path, never the accidental environment.

## Root cause

A bare command name was trusted to be a plain interpreter. The shim that answered provisions a project environment on first use, so resolving the name had write side effects that depend on the working directory.

## Why it was hard to see

The command was a read-only one-liner and nothing in its text suggested a write; the writes came from resolving the interpreter name, not from the command, and the tree comparison caught the added files. Deleting them proves nothing by itself: only a comparison against a fresh export afterwards showed the tree was restored, and that says nothing about network fetches or a shared cache outside it.

## Fix

Call interpreters by explicit absolute path in scratch copies and in other people's trees, compare the tree before and after any step called read-only, and report a local cleanup as a local cleanup, with network and shared-cache effects stated as unknown.

## Verification

Checked: after the environment was removed the archive matched a fresh export, the real repository was untouched, and later validation ran with the original explicit interpreter. Not checked: whether the install reached the network or changed a shared package cache.

## Transferable rule

> In scratch copies or anyone else's tree, call an interpreter by explicit absolute path, never a bare name a shim may answer, and compare the tree before and after every step called read-only; deleting what it created proves nothing alone: only a comparison against a fresh export shows the tree is restored, and even that does not show the run touched nothing outside it.

## Related

[INC-0369](./INC-0369-a-bare-syntax-check-resolved-to-a-different-runtime-that-ign.md) [INC-0256](./INC-0256-evidence-commands-ran-on-a-shimmed-runtime-instead-of-the-pi.md) [INC-0340](./INC-0340-a-fixture-that-linked-the-host-dependency-tree-let-the-packa.md)
