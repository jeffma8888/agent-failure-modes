# A cited baseline, count, line, or digest no longer matches its source

[Catalog](../README.md) / [spec-and-scope](README.md) / records-drift-or-lose-provenance

**Go here if:** A baseline, count, citation, finding, or ruling no longer matches its source; moved or signed bytes differ, or review re-reads unchanged ranges and misses the actual delta.

**Rule:** Pin derived records to current source revisions, preserve reviewed bytes, and reconcile citations, counts, rulings, and signatures against the exact source; diff unchanged ranges before reviewing the actual delta.

23 incidents, 40 occurrences. Ordered by occurrences, then severity, then id.

## Incidents

### [INC-0713](../../incidents/INC-0713-document-figures-were-written-without-computing-them-from-th.md) - Document figures were written without computing them from the underlying source at the time of writing
- occurrences 9, severity low, status mitigated
- **Signature:** A document states a count, line number or byte delta taken from an earlier computation, typed in, copied from a report header or written before the calculation that produces it.
- **Rule:** Compute every reported count, line number, or delta from the underlying file or exact strings before writing it; in a generated brief, insert values computed by the script that writes it.
- **Recurrences:**
  - 2026-11-29 - A cross-review brief typed eleven from a list; the count was nine fields and two notes with typographic quotes. The script comparison caught the fourth typed figure before sending. The generator now computes it; send no figure the script did not print.
  - 2026-11-29 - A curator's working notes in a cross-review said 21 dispositions and a 12-record topic where the files give 20 and 9 listed entries. The input lists recounting from the files among the curator's own checks. Rule here: recount a figure from the files before it leaves working notes.
  - 2026-11-29 - A draft verification record gave a typed fetch count. Checking its sentences against the work exposed the figure; it was computed before commit.
  - 2026-11-29 - A lead reported a spot check as 17 quotations on 10 pages to the maintainer, in a brief and in notes; the script lists 16 on 9, printed no total, and the lines were counted by eye. Next brief: a typed 33 on 21 became the computed 32 on 20. Rule: a report copies the script's printed total.
  - 2026-11-29 - In a brief generator, one figure in a three-item brief, a count of words, was typed rather than computed, and was wrong. Rule restated: every figure in a brief is computed, the small ones too.
  - 2026-11-29 - In a cross-review, a note came to 302 characters by arithmetic and was shortened; the script measures 300. Rule here: measure by script, not by arithmetic.
  - 2026-11-29 - The input counts this as the seventh time a figure was typed first: a generator for three cross-review briefs carried two typed figures. Proofreading found that one count was three, not two; the other figure was also typed rather than derived. The generator now computes both.
  - 2026-11-29 - Three figures typed into a brief template were replaced by computed ones before the brief was sent; the input counts this as the sixth time a figure was typed first, and lists writing the brief generator among its checks.

### [INC-0296](../../incidents/INC-0296-plan-line-anchors-drifted-with-each-plan-version.md) - Plan line anchors drifted with each plan version
- occurrences 4, severity medium, status fixed
- **Signature:** Correct line citations became off by one after a later plan revision.
- **Rule:** Cite plan rows by identity; line drift alone is not a finding
- **Recurrences:**
  - 2026-11-29 - A cross-review looked up a source entry by physical line number and got another entry. Matching by the source row ID exposed the error.
  - 2026-11-29 - In a cross-review, source entries looked up by physical line number returned other ids, and were reopened by identifier before any verdict. The input lists the ids in the output among the curator's own checks. Rule here: look a log entry up by its id, not by its line number.
  - 2026-11-29 - In a curator's revision, a lookup by file line number returned another entry and was redone by id. Not stated in the input: what the corrected lookup returned.

### [INC-0302](../../incidents/INC-0302-a-plan-revision-left-stale-operative-text-that-only-an-indep.md) - A plan revision left stale operative text that only an independent review caught
- occurrences 4, severity medium, status fixed
- **Signature:** A revised plan still directed work to a superseded file and carried wrong counts.
- **Rule:** After a revision, check every operative sentence and count against the replacement, using a reviewer who did not write it
- **Recurrences:**
  - 2026-11-29 - A correction was made in a document body but not in the document's own review log, where a row still quotes the old words; a cross-model reviewer found it in text that earlier review rounds and the lead's checks had passed.
  - 2026-11-29 - A new part was appended to a log row whose earlier part ended with a sentence the new part contradicts; the author reported it, and a third job replaced the sentence.
  - 2026-11-29 - A wrong count in a draft brief was first patched by adding a correction inside the sentence, which left the old count operative beside the new one; the writer rewrote the sentence whole before sending.

### [INC-0198](../../incidents/INC-0198-a-ledger-derived-from-a-token-range-went-stale-when-a-row-jo.md) - A ledger derived from a token range went stale when a row joined the range
- occurrences 3, severity medium, status fixed
- **Signature:** The ledger no longer matched the plan.
- **Rule:** Regenerate a ledger derived from a range at each revision and state the derived count
- **Recurrences:**
  - 2026-11-19 - Hand-typed incident and class counts in a public repository description went stale as the corpus grew. A human noticed; tools/sync_repo_meta.py now generates the description from the corpus and the push checklist requires it. Cost: stale metadata and correction; no time estimate.
  - 2026-11-27 - A traceability table and the per-item trace column represented the same mapping but disagreed in about twenty places. A consistency script exposed the divergence; compare the mappings mechanically or generate one from the other.

### [INC-0685](../../incidents/INC-0685-sentence-punctuation-changed-the-bytes-inside-purportedly-ex.md) - Sentence punctuation changed the bytes inside purportedly exact quotes
- occurrences 2, severity low, status mitigated
- **Signature:** An exact-span check cannot find the text inside the quotation marks, but finds it when surrounding sentence punctuation is removed.
- **Rule:** Keep added punctuation outside verbatim quotes and verify the complete text inside each pair of quotation marks against a contiguous span of the source.
- **Recurrences:**
  - 2026-11-29 - In a handoff, an author removed an ellipsis from inside a quotation. Caught by the author's own re-read of each quotation against its page. Rule restated: a quotation is character-exact, or it is a paraphrase without quotation marks.

### [INC-0055](../../incidents/INC-0055-a-scope-cut-was-mapped-against-the-previous-version-of-its-b.md) - A scope cut was mapped against the previous version of its baseline document
- occurrences 1, severity medium, status fixed
- **Signature:** A derived document cites a baseline by version label only, and the baseline has changed since the author last read it.
- **Rule:** Before mapping against a baseline document, read its current version and commit from disk and write that commit into the header of the derived document.

### [INC-0147](../../incidents/INC-0147-a-moved-history-row-was-silently-modernized-instead-of-stayi.md) - A moved history row was silently modernized instead of staying byte identical
- occurrences 1, severity medium, status fixed
- **Signature:** A move that is described as byte identical changes a this version label.
- **Rule:** Separate source-preserving relocation from attributed status changes.

### [INC-0194](../../incidents/INC-0194-a-citation-check-by-search-alone-could-miss-a-changed-fact.md) - A citation check by search alone could miss a changed fact
- occurrences 1, severity medium, status fixed
- **Signature:** A moved range was matched by text while its behavior changed.
- **Rule:** Compare cited ranges by diff when a version bump moves pinned-source citations

### [INC-0217](../../incidents/INC-0217-a-fixed-test-count-in-an-exit-criterion-went-stale.md) - A fixed test count in an exit criterion went stale
- occurrences 1, severity medium, status fixed
- **Signature:** The count no longer matched the suite.
- **Rule:** State an exit as the full active inventory with zero failed or skipped, name the qualifying-run rule, and disclose excluded runs

The 14 entries below are listed by title only so this node stays under 12 KB. Open the page, or run `python3 tools/afm.py show INC-XXXX`, for its signature and rule.

- [INC-0235](../../incidents/INC-0235-a-revision-review-could-re-read-an-unchanged-downstream-tabl.md) - A revision review could re-read an unchanged downstream table (n=1, medium)
- [INC-0326](../../incidents/INC-0326-a-signer-recomputed-the-declared-digest-before-signing-and-k.md) - A signer recomputed the declared digest before signing and kept the signature outside the hashed range (n=1, medium)
- [INC-0335](../../incidents/INC-0335-a-pinned-base-digest-froze-a-file-that-a-later-row-split-nee.md) - A pinned base digest froze a file that a later row split needed to change (n=1, medium)
- [INC-0338](../../incidents/INC-0338-a-review-pinned-before-the-fix-reported-findings-that-were-a.md) - A review pinned before the fix reported findings that were already closed (n=1, medium)
- [INC-0346](../../incidents/INC-0346-a-ruling-sent-in-a-message-was-never-written-to-the-ruling-l.md) - A ruling sent in a message was never written to the ruling log (n=1, medium)
- [INC-0639](../../incidents/INC-0639-a-number-the-user-said-in-conversation-was-stored-as-a-fact.md) - A number the user said in conversation was stored as a fact in long-term memory and scripts, though the user's own canonical document said otherwise (n=1, medium)
- [INC-0646](../../incidents/INC-0646-a-debrief-graded-an-answer-as-off-script-against-a-plan-stor.md) - A debrief graded an answer as off-script against a plan stored in memory six weeks earlier, and the plan had since changed (n=1, medium)
- [INC-0647](../../incidents/INC-0647-a-paraphrase-that-added-a-motive-to-a-ruled-out-role-type-ha.md) - A paraphrase that added a motive to a ruled-out role type hardened into an AI-only filter, and later sessions drafted declines the user's rubric did not support (n=1, medium)
- [INC-0680](../../incidents/INC-0680-re-checks-of-a-plan-revision-could-not-see-removed-condition.md) - Re-checks of a plan revision could not see removed conditions: one listed cells that got shorter, one checked only added text (n=1, medium)
- [INC-0659](../../incidents/INC-0659-a-reviewer-called-a-correct-release-count-wrong-because-the.md) - A reviewer called a correct release count wrong because the feed had moved on since the document's date, and the real defect was a missing as-of date (n=1, low)
- [INC-0721](../../incidents/INC-0721-a-record-drafted-from-an-earlier-log-entry-still-said-a-corr.md) - A record drafted from an earlier log entry still said a correction was due after it had been made (n=1, low)
- [INC-0727](../../incidents/INC-0727-a-page-credited-with-a-feature-gives-the-feature-an-experime.md) - A page credited with a feature gives the feature an experimental status, which a replacement and two applied gap sentences leave out (n=1, low)
- [INC-0732](../../incidents/INC-0732-a-lead-relayed-an-unverified-count-discrepancy-before-openin.md) - A lead relayed an unverified count discrepancy before opening a topic page (n=1, low)
- [INC-0737](../../incidents/INC-0737-a-log-entry-stated-an-untested-cause-as-fact.md) - A log entry stated an untested cause as fact (n=1, low)
