---
id: INC-0694
title: A pre-relay simulation found an unlisted capability in one review amendment and gate changes for thirteen stories from dependency edits
date: 2026-11-27
classes: [false-green, delegation, spec-and-scope]
severity: medium
status: mitigated
topic: false-green/oracle-or-claim-written-from-memory
occurrences: 13
---

# INC-0694 - A pre-relay simulation found an unlisted capability in one review amendment and gate changes for thirteen stories from dependency edits

**Catalog:** [root](../catalog/README.md) / [false-green](../catalog/false-green/README.md) / [A test oracle, locator or review claim came from memory, not source](../catalog/false-green/oracle-or-claim-written-from-memory.md)

**Cost:** The simulation exposed one unlisted capability and changes to the inherited gates of thirteen stories that the review had not reported; no downstream effect or repair time was stated.

## Signature - how you recognise it

A review supplies ready-made replacement text for its repairs and the lead forwards it; nobody has applied it to the document and looked at what else changes.

## What happened

A reviewer of a planning document supplied exact replacement text for its repairs, and in earlier rounds the lead had passed such text to the author as given. This time the lead simulated it before sending: it applied the replacements to a copy, diffed the gates each story inherits, and read each replacement against its requirement. One replacement turned out to require a client capability (reading audit through the command-line client) that the requirement's command list does not include and that the plan leaves to a design document to decide. The dependency edits also changed which gates thirteen stories inherit, which the review did not report.

## Root cause

Earlier rounds forwarded exact replacements as supplied. In this round the review did not report the downstream effect of the dependency edits.

## Why it was hard to see

Ready-to-paste text can look complete even though its assumptions and downstream effects need separate checks against the requirement and the dependency graph.

## Fix

Before relaying, the lead applied the replacements to a copy, diffed the inherited gates and read each replacement against its requirement. Rule adopted: any conflict found this way goes to both reviewer and author for a ruling.

## Verification

Checked: the replacements were applied to a copy, the inherited gates were diffed, and each replacement was read against its requirement. Not stated in the input: whether the replacement text relayed as given in earlier rounds was re-examined, how the conflict was ruled, or what was done about the changed gates.

## Transferable rule

> Treat a reviewer's suggested fix as unreviewed text: before forwarding it, apply it to a copy, hold it to the same checks as the author's text (its sources, decisions reserved elsewhere, inherited gates), and send any conflict to both reviewer and author for a ruling.

## Recurrences

Occurrences: 13. Repeats of this failure are recorded here instead of as new incidents.

- 2026-11-29 - A cross-reviewer nearly asked to rewrite two fields. Re-reading the source showed that it supports their mapping of three checks to three faults, and that the rewrite would drop a stated fact. Rule: check a finding against its source in both directions before writing it.
- 2026-11-29 - A curator checked each of a reviewer's replacement texts against its source row: applied as written, they would have dropped six facts the rows state, so six became third texts. A replacement that removes an unsupported sentence can also remove a supported one.
- 2026-11-29 - A curator tested a reviewer's replacement texts by asking whether each clause could be pointed to in its source, and found six that dropped a stated fact or added an unstated one, and one more addition in a field no finding covered. Apply the support test to a reviewer's replacement text as well.
- 2026-11-29 - A field set that a curator in a cross-review proposed for a merged record called a plan author's revision run a review. The input names the lead, reading the proposed text against the source's who cell. Rule: text proposed for a record names each run as its source does.
- 2026-11-29 - A reviewer reported that three phrases in its own earlier suggested fixes were stronger or less precise than their pages. Rule recorded: verify a suggested fix against its page as strictly as the text it replaces.
- 2026-11-29 - A reviewer's suggested fix, three dated bullets on ownership, would have repeated facts the document already states; the author pointed to the existing bullets and put the choice to the reviewer. Self-reported. Rule: before applying a suggested addition, search the document for its facts.
- 2026-11-29 - Four of a reviewer's replacement texts carried words their pages lack; the author checked each against a fresh fetch and used the page's words.
- 2026-11-29 - In a cross-review, a curator's first replacement for one field dropped a fact the original took from its source, that the checker ran again. It was caught on re-reading and rewritten before it went into the file.
- 2026-11-29 - In a revision, a reviewer's replacement text attributed a phrase to an earlier log entry where the source attributes it to the record drafted from that entry. Checked against the source before it was applied, it became a third text. Rule: check a replacement against its source before applying it.
- 2026-11-29 - In a revision, a reviewer's replacement title for one record credited a comparison table with what a vendor's pages document. The input lists checking each replacement against its source among the curator's own checks. Rule here: check a replacement against its source in both directions.
- 2026-11-29 - In a revision, two of three proposed texts for a note used words the source does not: a run label, and report for message. The input lists checking each replacement against its source. Rule here: check replacements against the source in both directions, word by word, even when short.
- 2026-11-29 - Two of a reviewer's replacement sentences dropped small supported facts and were not applied as written; the input lists checking each replacement against its page in both directions among the author's checks.

## Related

[INC-0062](./INC-0062-a-reviewer-s-claim-about-framework-behaviour-was-wrong-and-a.md) [INC-0220](./INC-0220-a-reviewer-proposed-text-was-at-risk-of-being-applied-by-its.md) [INC-0576](./INC-0576-a-reviewer-tested-a-proposed-supersession-line-with-the-real.md) [INC-0057](./INC-0057-a-revision-that-closed-every-finding-introduced-new-defects.md) [INC-0667](./INC-0667-a-requirements-document-s-option-set-settled-a-question-the.md)
