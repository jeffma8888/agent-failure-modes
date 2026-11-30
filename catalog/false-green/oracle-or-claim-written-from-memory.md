# A test oracle, locator or review claim came from memory, not source

[Catalog](../README.md) / [false-green](README.md) / oracle-or-claim-written-from-memory

**Go here if:** A locator never matches, an absence check matches a hidden input the library renders, an assertion expects what the design never defined, an identifier is slightly wrong, or a behavior claim is false.

**Rule:** Bind every oracle, locator, identifier and behavior claim to its source of truth at the installed or pinned version: cite the line that renders or defines it and search for each name. Treat a fix or review claim as a new claim to verify, and review independently by deriving your own list before reading the author's. Run a new root green on unchanged code before any mutation.

15 incidents, 35 occurrences. Ordered by occurrences, then severity, then id.

## Incidents

### [INC-0694](../../incidents/INC-0694-a-pre-relay-simulation-found-an-unlisted-capability-in-one-r.md) - A pre-relay simulation found an unlisted capability in one review amendment and gate changes for thirteen stories from dependency edits
- occurrences 13, severity medium, status mitigated
- **Signature:** A review supplies ready-made replacement text for its repairs and the lead forwards it; nobody has applied it to the document and looked at what else changes.
- **Rule:** Treat a reviewer's suggested fix as unreviewed text: before forwarding it, apply it to a copy, hold it to the same checks as the author's text (its sources, decisions reserved elsewhere, inherited gates), and send any conflict to both reviewer and author for a ruling.
- **Recurrences:**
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

### [INC-0056](../../incidents/INC-0056-test-seams-declared-from-memory-carried-wrong-field-names-an.md) - Test seams declared from memory carried wrong field names, and a bulk replacement silently missed a row
- occurrences 5, severity medium, status fixed
- **Signature:** A test oracle or interface section lists identifiers that nobody has searched for in the design, and the document has had bulk edits applied by script.
- **Rule:** Search for every identifier you put into a test oracle; never declare a seam from memory. Make each bulk replacement assert its expected match count.
- **Recurrences:**
  - 2026-11-29 - A pattern in a lead's fetch script assumed that every source line begins with an address; one begins with a title, and the script's assertion stopped it before any fetch.
  - 2026-11-29 - An assertion in a brief generator used a finding-heading format typed from memory of an earlier round. The section used a different format, and the assertion stopped the script before any write.
  - 2026-11-29 - In a price spot check, a pattern for per-user wording typed from memory missed a page that writes the unit with slashes. The failure was read and traced to the pattern.
  - 2026-11-29 - Two of a lead's 127 fact checks failed on its own guess at a page's wording: a link broke one expected span, and the document does not attribute the other term to that page. Neither was a defect in a cited fact; each failure was read against the page before it was called one.

### [INC-0062](../../incidents/INC-0062-a-reviewer-s-claim-about-framework-behaviour-was-wrong-and-a.md) - A reviewer's claim about framework behaviour was wrong, and accepting it would have put a wrong assertion into the tests
- occurrences 3, severity medium, status mitigated
- **Signature:** A review finding states what a library or framework does, in confident terms, and the proposed change follows directly from that statement.
- **Rule:** A reviewer's statement about framework or library behaviour is a hypothesis with the same standing as the author's. Verify it at the pinned version, reading the whole function, before it changes a test or a design.
- **Recurrences:**
  - 2026-11-25 - A research reviewer counted ten partner hosts on a page that lists eleven; the author read the fetched page instead of copying the review's number. A reviewer's fact about a source page is a hypothesis to verify, as with framework behaviour.
  - 2026-11-25 - A reviewer attributed a changelog fact to the newest release, and the lead copied that attribution into a revision brief and long-term memory without opening the release page; the author's fetch showed it shipped several releases earlier.

### [INC-0657](../../incidents/INC-0657-documentation-urls-were-cited-from-memory-five-links-returne.md) - Documentation URLs were cited from memory: five links returned 404
- occurrences 3, severity medium, status mitigated
- **Signature:** A cited URL has no fetch behind it in the current revision, and the link returns 404.
- **Rule:** Fetch every URL before you cite it or hand it to anyone, and copy it from the page that loaded; quote only text from a fetch made in the revision that cites it. A remembered or reconstructed route is a guess, and so is wording from an earlier visit.
- **Recurrences:**
  - 2026-11-29 - A provider count quoted from a vendor page in the previous draft was no longer on the page when fetched again. Self-reported; taken from notes of the author's final message, which was not re-read. Rule restated: fetch again every page a changed line cites; remove or re-source a figure gone from it.
  - 2026-11-29 - A reviewer's guessed URL returned 404 where the URL cited in the text returned 200; the reviewer reported it among its own learnings.

### [INC-0523](../../incidents/INC-0523-three-test-roots-by-three-authors-used-the-same-guessed-loca.md) - Three test roots by three authors used the same guessed locator for a generated field that the installed library does not render
- occurrences 2, severity medium, status mitigated
- **Signature:** Several browser tests scope a generated field by a role or label that its library never renders.
- **Rule:** Do not guess a locator for a generated field; cite the installed source line that renders it, and when one guess is found, audit every root for the same guess.
- **Recurrences:**
  - [INC-0530](../../incidents/INC-0530-an-icon-only-button-had-no-accessible-name-so-a-role-name-lo.md) - 2026-11-02 - An icon-only button had no accessible name, so a role-name locator could never match and the test timed out

### [INC-0042](../../incidents/INC-0042-self-review-does-not-catch-recurrences-of-your-own-documente.md) - Self-review does not catch recurrences of your own documented rules
- occurrences 1, severity high, status mitigated
- **Signature:** An artifact passes its author's careful self-review, and an independent pass immediately finds defects that match rules the author can quote from memory.
- **Rule:** Self-review is graded by the context that produced the defect, so a rule can be perfectly known and still not applied - knowing and executing are different capabilities. Use an independent verifier with access to the artifact and primary sources but NOT your reasoning, and treat a recurrence as evidence about the enforcement point, never as a reason to reword the rule.

The 8 entries below are listed by title only so this node stays under 12 KB. Open the page, or run `python3 tools/afm.py show INC-XXXX`, for its signature and rule.

- [INC-0057](../../incidents/INC-0057-a-revision-that-closed-every-finding-introduced-new-defects.md) - A revision that closed every finding introduced new defects in the seams it added (n=1, medium)
- [INC-0061](../../incidents/INC-0061-exhaustive-test-wording-created-expectations-the-design-neve.md) - Exhaustive test wording created expectations the design never defined (n=1, medium)
- [INC-0234](../../incidents/INC-0234-a-ledger-review-that-started-from-the-author-list-could-inhe.md) - A ledger review that started from the author list could inherit its gaps (n=1, medium)
- [INC-0527](../../incidents/INC-0527-an-absence-check-for-a-hidden-field-matched-the-hidden-input.md) - An absence check for a hidden field matched the hidden input the library renders, so a regression root was red on unchanged code (n=1, medium)
- [INC-0455](../../incidents/INC-0455-a-provenance-check-that-the-generator-can-never-satisfy-the.md) - A provenance check that the generator can never satisfy: the zero parent id on every snapshot (n=1, low)
- [INC-0578](../../incidents/INC-0578-not-visible-was-the-wrong-oracle-for-a-collapsed-sidebar-bec.md) - Not visible was the wrong oracle for a collapsed sidebar, because the closed navigation stays in the page with opacity zero and inert (n=1, low)
- [INC-0651](../../incidents/INC-0651-an-author-self-certified-review-findings-as-fixed-inside-the.md) - An author self-certified review findings as fixed inside the document being reviewed (n=1, low)
- [INC-0724](../../incidents/INC-0724-after-a-context-compaction-an-author-continued-from-its-memo.md) - After a context compaction an author continued from its memory of the done criteria while the brief lay on disk (n=1, low)
