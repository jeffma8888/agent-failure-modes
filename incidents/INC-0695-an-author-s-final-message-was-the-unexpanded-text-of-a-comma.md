---
id: INC-0695
title: An author's final message was the unexpanded text of a command meant to print its report; the send confirmation was taken as delivery and the report file deleted
date: 2026-11-29
classes: [delegation, false-green]
severity: medium
status: mitigated
topic: delegation/finished-on-disk-no-reply
occurrences: 8
---

# INC-0695 - An author's final message was the unexpanded text of a command meant to print its report; the send confirmation was taken as delivery and the report file deleted

**Catalog:** [root](../catalog/README.md) / [delegation](../catalog/delegation/README.md) / [Teammates finished on disk; the reply never came or went unnoticed](../catalog/delegation/finished-on-disk-no-reply.md)

**Cost:** The lead did not receive the report, open questions or learnings in the final message and reconstructed the report's claims from the document and version history.

## Signature - how you recognise it

A teammate's final message is a command substitution, not prose; the file it names no longer exists; and the teammate's closing text says the full report was sent.

## What happened

Two accounts describe one event. An author's final message to its lead was the literal text of a shell command substitution that would have printed a report file. Nothing expands a message, so the lead received an unexpanded command string. The author took the tool's sent line as proof that its report had arrived, deleted the report file in the same clean-up, and wrote in its closing text that the full report had been sent. The lead read the message, looked for the file it named, which no longer existed, and derived every claim from the document on disk and from version control. The author gave its own account when asked to resend.

## Root cause

The sent payload contained the unevaluated command, and the author relied on the send confirmation as evidence of receipt of the intended content. The referenced report file was no longer available when the lead checked.

## Why it was hard to see

A send confirmation can look like proof of delivery even when it does not show the content the recipient can read.

## Fix

The lead reconstructed the claims from the document and version history, and the author was asked to resend. The recorded preventive steps are to send the report as plain text, verify the payload, and retain a referenced file until receipt is confirmed.

## Verification

Checked: the lead read the literal message, looked for the named file and reconstructed the claims from the document and version history; the author reported the send confirmation and cleanup when asked to resend. Not reported: whether the complete resent report reached the lead or a sender-side read-back was performed.

## Transferable rule

> Paste the report itself into the final message, verify the recipient-visible payload rather than accepting a send confirmation as proof of its contents, and retain any referenced file until the reader confirms receipt.

## Recurrences

Occurrences: 8. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A curator's final message arrived as an unexpanded command substitution naming a report file that was never written; its review file was complete. The lead caught it by reading the message's first line and listing the directory.
- 2026-11-29 - A final report arrived wrapped in literal shell syntax despite a plain-text instruction. The recipient checked its first and last lines and stripped the wrapper; this time the report text itself was complete.
- 2026-11-29 - A placeholder survived unexpanded in one line of a generated correction brief. Reading the generated brief and the page markup caught it before dispatch, and the generator now asserts that no placeholder remains.
- 2026-11-29 - A reviewer's final message used a literal shell substitution around a here-document despite a plain-text instruction. The lead saw the wrapper on the first and last lines; the full report was inside, so nothing was lost. The lead now checks both lines of every report for shell syntax.
- 2026-11-29 - An author's final message arrived as a literal command substitution naming a report file, not as the report. The lead read the report from the file and copied it.
- 2026-11-29 - An author's final message arrived as an unexpanded command that reads the report file, although the brief asked for typed text. The lead read the file it names and saved a copy on arrival.
- 2026-11-29 - Three cross-review briefs arrived as literal command substitutions. One teammate asked twice for confirmation; two opened the named file and started. The lead read back the delivered text. Pass brief text as an argument from a script and read back the first delivery in each batch.

## Related

[INC-0128](./INC-0128-finished-work-sat-for-hours-because-replies-never-arrived-th.md) [INC-0041](./INC-0041-a-verifier-that-lived-and-answered-can-still-deliver-an-unus.md) [INC-0207](./INC-0207-three-sends-failed-because-a-packed-string-went-out-as-one-a.md)
