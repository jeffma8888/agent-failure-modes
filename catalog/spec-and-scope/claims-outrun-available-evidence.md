# Claims or instructions say more than the evidence supports

[Catalog](../README.md) / [spec-and-scope](README.md) / claims-outrun-available-evidence

**Go here if:** A question is already answered, a diagnosis is only conditional, a value has no source, or a landing summary claims more work than the author delivered.

**Rule:** Write each claim from the primary artifact or confirmed observation, mark unavailable facts and owner-bound gaps explicitly, and never replace missing evidence with an expected outcome or requested scope.

25 incidents, 56 occurrences. Ordered by occurrences, then severity, then id.

## Incidents

### [INC-0692](../../incidents/INC-0692-a-rewrite-of-private-notes-into-generic-records-added-five-d.md) - A rewrite of private notes into generic records added five details that the source rows do not contain
- occurrences 11, severity low, status mitigated
- **Signature:** A generic record states a detail, for example a consequence, that reads naturally but cannot be pointed to in the row it was written from.
- **Rule:** Compare every factual clause of a generalized record with its source row before validating and remove any claim the row does not state, such as an unstated consequence: a rewrite may drop detail but never add it.
- **Recurrences:**
  - 2026-11-29 - A cross-review found clauses the source rows do not state in every one of a curator's ten records (36 finding rows), after the curator's re-read had asked whether each sentence was plausible given its source row, not whether each clause could be pointed to in it. Point to the clause in the source.
  - 2026-11-29 - A curator's clause check removed four phrases it had inferred.
  - 2026-11-29 - A curator's drafts added details that are not in their sources; the curator found them on its own re-read of each draft against its source before finishing. Rule restated: re-read every drafted sentence against its source.
  - 2026-11-29 - A curator's own support pass removed about eight additions that the sources do not state. Rule restated: check each clause against its source before reporting, not after.
  - 2026-11-29 - A curator's support pass removed a presupposition about why a fetch returned compressed bytes: its source gives the result and the recommended fix, not the fetch configuration. Rule here: a cause the source does not state is not written as a fact.
  - 2026-11-29 - A curator's support pass removed a run name, an actor and two clauses that the source does not state.
  - 2026-11-29 - A curator's support pass removed three unsupported clauses, among them words saying that a rule was adopted where the source only records the rule. Rule here: a rule that a source records is recorded, not adopted, unless the source says it was applied.
  - 2026-11-29 - Five phrases in two draft log entries were corrected against the reviewer's section before writing. One said a heading was dropped; the source said the extraction counted it once and the raw page showed a second hit.
  - 2026-11-29 - In a curation revision, one record had to be reworded because a how-caught cell that lists several checks for several slips does not say which check caught which slip. Self-reported. Rule here: such a cell supports only that the input lists the check.
  - 2026-11-29 - The first draft of a curator's review log said a call ended in a traceback where the source says the status was printed next to a traceback; it was rewritten. The input lists re-reading the log against the quoted words among the curator's own checks.

### [INC-0626](../../incidents/INC-0626-a-landing-subject-was-written-from-the-lead-s-expectation-of.md) - A landing subject was written from the lead's expectation of what a plan revision covered, and the author report said less
- occurrences 6, severity low, status mitigated
- **Signature:** A commit subject names a wider range than the artifact it lands.
- **Rule:** Write a landing subject from the artifact's own header or report, not from what you expect it covers.
- **Recurrences:**
  - [INC-0631](../../incidents/INC-0631-a-landing-subject-s-assignment-range-was-again-written-from.md) - 2026-11-07 - A landing subject's assignment range was again written from the lead's own brief instead of the author report; the second time
  - 2026-11-27 - A plan review log overstated what a work item covered when the author summarized it from memory. The author caught it by rereading the item; quote the item when recording its scope.
  - 2026-11-29 - A lead wrote an exact expected count of changed lines (20) into a teammate's brief before running the comparison that gives it; the comparison, run before sending, gave 21. Compute a figure, then write it.
  - 2026-11-29 - A lead's coordination note gave a dependency-edge count from memory (43) where the reviewer's count was 37; the figure should have been copied from the report that holds it.
  - 2026-11-29 - A lead's draft revision brief named the wrong curator as the one who had reported a slip. Caught by re-reading the brief against the two reports and corrected before sending. Rule: attribute a report from the report itself, opened at the time of writing, not from memory of which thread said it.

### [INC-0676](../../incidents/INC-0676-topic-grouping-was-mistaken-for-evidence-that-neighbouring-i.md) - Topic grouping was mistaken for evidence that neighbouring incidents were repeats
- occurrences 5, severity low, status mitigated
- **Signature:** A taxonomy pass marks same-topic neighbours as repeats even though their mechanisms or preventing rules differ.
- **Rule:** Mark a repeat only after comparing the candidate and canonical for the same mechanism AND the same preventing rule; topic membership or lexical similarity alone never establishes recurrence.
- **Recurrences:**
  - 2026-11-29 - In a cross-review, a curator compared three modules and found two wrong links in its own: a foreground deadline filed as a clipped read and an uncomputed figure filed as a summary from expectation. Neither canonical rule would have prevented its case.
  - 2026-11-29 - In a cross-review, a curator held that a record of its own module should be merged into another module's record after applying the same-rule test in one direction only; run in both directions, its record's rule would not have prevented the other slip. The input names the lead's ruling for the merge.
  - 2026-11-29 - Reviewing another module, a curator nearly decided two verdicts on a shared root cause alone, before testing whether the existing record's rule is one the new case's author could have followed. Caught on the curator's own re-reads.
  - 2026-11-29 - Two duplicate hints from a lead did not hold when a curator compared cases with the proposed records: a spliced quote was a repeat, and recalled file names fit another record. Rule restated: a lead's hint is a lead, not a ruling; the curator tests it against the target record's rule.

The 21 entries below are listed by title only so this node stays under 12 KB. Open the page, or run `python3 tools/afm.py show INC-XXXX`, for its signature and rule.

- [INC-0714](../../incidents/INC-0714-drafts-and-citations-were-written-without-the-reads-they-dep.md) - Drafts and citations were written without the reads they depended on (n=5, low)
  - recurrences: 4 dated repeat(s)
- [INC-0648](../../incidents/INC-0648-a-current-project-thesis-relied-on-a-shutdown-report-that-ha.md) - A current project thesis relied on a shutdown report that had already been reversed (n=4, medium)
  - recurrences: 3 dated repeat(s)
- [INC-0701](../../incidents/INC-0701-a-review-log-said-a-phrase-was-gone-even-though-the-current.md) - A review log said a phrase was gone even though the current source page contained it (n=4, low)
  - recurrences: 3 dated repeat(s)
- [INC-0662](../../incidents/INC-0662-two-derived-summaries-repeated-a-pricing-unit-error-and-near.md) - Two derived summaries repeated a pricing unit error and nearly corroborated each other (n=2, medium)
  - recurrences: 1 dated repeat(s)
- [INC-0089](../../incidents/INC-0089-a-qa-question-claimed-a-credential-or-fact-was-undefined-whe.md) - A QA question claimed a credential or fact was undefined when the cut already defined it, and a restore through a gated write needed a satisfying seed (n=2, low)
  - recurrences: 1 dated repeat(s)
- [INC-0413](../../incidents/INC-0413-an-acceptance-document-cited-a-ruling-that-did-not-yet-exist.md) - An acceptance document cited a ruling that did not yet exist when it was signed (n=2, low)
  - recurrences: 1 dated repeat(s)
- [INC-0300](../../incidents/INC-0300-a-ruling-presumed-the-result-its-check-would-show.md) - A ruling presumed the result its check would show (n=1, medium)
- [INC-0306](../../incidents/INC-0306-a-conditional-diagnosis-was-closed-from-the-actor-s-account.md) - A conditional diagnosis was closed from the actor's account and the code path (n=1, medium)
- [INC-0643](../../incidents/INC-0643-a-knowledge-base-digest-s-inference-about-a-past-decision-wa.md) - A knowledge-base digest's inference about a past decision was written into the user's notes as the decision, and the primary record said the opposite (n=1, medium)
- [INC-0645](../../incidents/INC-0645-the-agent-taught-its-own-testability-choice-a-query-function.md) - The agent taught its own testability choice, a query function passed in as a parameter, as a property of the problem the source posed (n=1, medium)
- [INC-0656](../../incidents/INC-0656-provider-technical-properties-were-asserted-from-a-category.md) - Provider technical properties were asserted from a category label, one consumer's configuration and a marketing page, not from the provider's technical documentation (n=1, medium)
- [INC-0660](../../incidents/INC-0660-two-servers-licences-were-presumed-from-their-projects-permi.md) - Two servers' licences were presumed from their projects' permissive SDKs, and both packaged servers shipped under source-available licences (n=1, medium)
- [INC-0668](../../incidents/INC-0668-an-options-analysis-eliminated-alternatives-on-blocking-cons.md) - An options analysis eliminated alternatives on blocking cons that the cited sources did not support (n=1, medium)
- [INC-0706](../../incidents/INC-0706-a-lead-logged-a-reviewer-s-fault-on-an-author-s-word-without.md) - A lead logged a reviewer's fault on an author's word without opening the review or the page, and a public record repeated the false claim (n=1, medium)
- [INC-0717](../../incidents/INC-0717-an-analysis-said-nobody-covers-a-combination-that-a-competit.md) - An analysis said nobody covers a combination that a competitor's pages document for a product in its own comparison table (n=1, medium)
- [INC-0431](../../incidents/INC-0431-interim-content-was-signed-as-clearly-marked-placeholder-cop.md) - Interim content was signed as clearly marked placeholder copy instead of being invented as sourced (n=1, low)
- [INC-0503](../../incidents/INC-0503-a-brief-stated-a-baseline-environment-from-a-compacted-summa.md) - A brief stated a baseline environment from a compacted summary, and the baseline script showed the opposite (n=1, low)
- [INC-0538](../../incidents/INC-0538-a-dispatch-draft-marked-every-unsourced-value-for-the-lead-t.md) - A dispatch draft marked every unsourced value for the lead to bind instead of guessing (n=1, low)
- [INC-0593](../../incidents/INC-0593-a-packet-author-who-could-not-read-the-rulings-file-marked-e.md) - A packet author who could not read the rulings file marked every claim resting on it, so the recheck knew what to verify (n=1, low)
- [INC-0698](../../incidents/INC-0698-a-high-confidence-label-in-an-approved-document-leaned-in-pa.md) - A HIGH confidence label in an approved document leaned in part on a self-reported post whose linked repository no longer resolves (n=1, low)
- [INC-0704](../../incidents/INC-0704-a-brief-named-the-edge-that-gives-a-story-its-new-prerequisi.md) - A brief named the edge that gives a story its new prerequisite from reading the table, without querying the dependency graph, and the path was wrong (n=1, low)
