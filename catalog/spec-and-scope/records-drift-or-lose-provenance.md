# A cited baseline, count, line, or digest no longer matches its source

[Catalog](../README.md) / [spec-and-scope](README.md) / records-drift-or-lose-provenance

**Go here if:** A baseline, count, citation, finding, or ruling no longer matches its source; moved or signed bytes differ, or review re-reads unchanged ranges and misses the actual delta.

**Rule:** Pin derived records to current source revisions, preserve reviewed bytes, and reconcile citations, counts, rulings, and signatures against the exact source; diff unchanged ranges before reviewing the actual delta.

20 incidents, 28 occurrences. Ordered by occurrences, then severity, then id.

## Incidents

### [INC-0713](../../incidents/INC-0713-document-figures-were-written-without-computing-them-from-th.md) - Document figures were written without computing them from the underlying source at the time of writing
- occurrences 4, severity low, status mitigated
- **Signature:** A document states a count, line number or byte delta taken from an earlier computation, typed in, copied from a report header or written before the calculation that produces it.
- **Rule:** Compute every reported count, line number, or delta from the underlying file or exact strings before writing it; in a generated brief, insert values computed by the script that writes it.
- **Recurrences:**
  - 2026-11-29 - A cross-review brief typed eleven from a list; the count was nine fields and two notes with typographic quotes. The script comparison caught the fourth typed figure before sending. The generator now computes it; send no figure the script did not print.
  - 2026-11-29 - A lead reported a spot check as 17 quotations on 10 pages to the maintainer, in a brief and in notes; the script lists 16 on 9, printed no total, and the lines were counted by eye. Next brief: a typed 33 on 21 became the computed 32 on 20. Rule: a report copies the script's printed total.
  - 2026-11-29 - Three figures typed into a brief template were replaced by computed ones before the brief was sent; the input counts this as the sixth time a figure was typed first, and lists writing the brief generator among its checks.

### [INC-0198](../../incidents/INC-0198-a-ledger-derived-from-a-token-range-went-stale-when-a-row-jo.md) - A ledger derived from a token range went stale when a row joined the range
- occurrences 3, severity medium, status fixed
- **Signature:** The ledger no longer matched the plan.
- **Rule:** Regenerate a ledger derived from a range at each revision and state the derived count
- **Recurrences:**
  - 2026-11-19 - Hand-typed incident and class counts in a public repository description went stale as the corpus grew. A human noticed; tools/sync_repo_meta.py now generates the description from the corpus and the push checklist requires it. Cost: stale metadata and correction; no time estimate.
  - 2026-11-27 - A traceability table and the per-item trace column represented the same mapping but disagreed in about twenty places. A consistency script exposed the divergence; compare the mappings mechanically or generate one from the other.

### [INC-0296](../../incidents/INC-0296-plan-line-anchors-drifted-with-each-plan-version.md) - Plan line anchors drifted with each plan version
- occurrences 2, severity medium, status fixed
- **Signature:** Correct line citations became off by one after a later plan revision.
- **Rule:** Cite plan rows by identity; line drift alone is not a finding
- **Recurrences:**
  - 2026-11-29 - A cross-review looked up a source entry by physical line number and got another entry. Matching by the source row ID exposed the error.

### [INC-0302](../../incidents/INC-0302-a-plan-revision-left-stale-operative-text-that-only-an-indep.md) - A plan revision left stale operative text that only an independent review caught
- occurrences 2, severity medium, status fixed
- **Signature:** A revised plan still directed work to a superseded file and carried wrong counts.
- **Rule:** After a revision, check every operative sentence and count against the replacement, using a reviewer who did not write it
- **Recurrences:**
  - 2026-11-29 - A wrong count in a draft brief was first patched by adding a correction inside the sentence, which left the old count operative beside the new one; the writer rewrote the sentence whole before sending.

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

### [INC-0235](../../incidents/INC-0235-a-revision-review-could-re-read-an-unchanged-downstream-tabl.md) - A revision review could re-read an unchanged downstream table
- occurrences 1, severity medium, status fixed
- **Signature:** The unchanged part cost review time and hid the real delta.
- **Rule:** Diff the downstream table first when a revision only adds upstream rows

### [INC-0326](../../incidents/INC-0326-a-signer-recomputed-the-declared-digest-before-signing-and-k.md) - A signer recomputed the declared digest before signing and kept the signature outside the hashed range
- occurrences 1, severity medium, status fixed
- **Signature:** A declared digest was about to be signed without the signer having hashed the bytes.
- **Rule:** A signature binds to bytes the signer has hashed himself, and appending the signature must not change the hashed range

### [INC-0335](../../incidents/INC-0335-a-pinned-base-digest-froze-a-file-that-a-later-row-split-nee.md) - A pinned base digest froze a file that a later row split needed to change
- occurrences 1, severity medium, status fixed
- **Signature:** A needed edit to a file would have invalidated the digest that prepared patches pin.
- **Rule:** When prepared patches pin a file's digest, treat that file as frozen and route every change through a later patch with the same regenerate caveat

### [INC-0338](../../incidents/INC-0338-a-review-pinned-before-the-fix-reported-findings-that-were-a.md) - A review pinned before the fix reported findings that were already closed
- occurrences 1, severity medium, status fixed
- **Signature:** A review of an older checkpoint listed findings as open that had since been fixed and closed.
- **Rule:** When a review's pin is older than the latest fix, land it with a note naming the commit and review that supersede each stale finding

### [INC-0346](../../incidents/INC-0346-a-ruling-sent-in-a-message-was-never-written-to-the-ruling-l.md) - A ruling sent in a message was never written to the ruling log
- occurrences 1, severity medium, status fixed
- **Signature:** A reviewer found a ruling missing from the log, and it had to be reconstructed from message text with a caveat.
- **Rule:** Write a ruling into the log in the same step as sending it; a ruling that exists only in a message is invisible to every other reader

### [INC-0639](../../incidents/INC-0639-a-number-the-user-said-in-conversation-was-stored-as-a-fact.md) - A number the user said in conversation was stored as a fact in long-term memory and scripts, though the user's own canonical document said otherwise
- occurrences 1, severity medium, status mitigated
- **Signature:** A figure in the agent's memory or scripts traces back to one thing the user said, and the user's canonical document gives a different figure.
- **Rule:** Store a number someone states as a quote with its source, never as a fact; promote it only after it matches the canonical document, and surface any conflict to the person instead of resolving it yourself.

### [INC-0646](../../incidents/INC-0646-a-debrief-graded-an-answer-as-off-script-against-a-plan-stor.md) - A debrief graded an answer as off-script against a plan stored in memory six weeks earlier, and the plan had since changed
- occurrences 1, severity medium, status mitigated
- **Signature:** A grade or a draft depends on a stored preference much older than the decision it gates, and the person's current statement differs from it.
- **Rule:** Before scoring an answer as off-script, confirm the script still matches the person's current plan; date every stored preference that drives a grade or a draft, and re-confirm it if it is older than the decision it gates.

### [INC-0647](../../incidents/INC-0647-a-paraphrase-that-added-a-motive-to-a-ruled-out-role-type-ha.md) - A paraphrase that added a motive to a ruled-out role type hardened into an AI-only filter, and later sessions drafted declines the user's rubric did not support
- occurrences 1, severity medium, status mitigated
- **Signature:** A stored preference line states a motive or positive goal where the source stated only an exclusion, and a later decline cites that goal as its reason.
- **Rule:** When compressing a preference, keep its polarity and scope (out versus merely ranked lower); never turn a motive clause into a gate, and use a stored preference as a reject reason only if it agrees with the rubric that scores it.

The 3 entries below are listed by title only so this node stays under 12 KB. Open the page, or run `python3 tools/afm.py show INC-XXXX`, for its signature and rule.

- [INC-0680](../../incidents/INC-0680-re-checks-of-a-plan-revision-could-not-see-removed-condition.md) - Re-checks of a plan revision could not see removed conditions: one listed cells that got shorter, one checked only added text (n=1, medium)
- [INC-0659](../../incidents/INC-0659-a-reviewer-called-a-correct-release-count-wrong-because-the.md) - A reviewer called a correct release count wrong because the feed had moved on since the document's date, and the real defect was a missing as-of date (n=1, low)
- [INC-0721](../../incidents/INC-0721-a-record-drafted-from-an-earlier-log-entry-still-said-a-corr.md) - A record drafted from an earlier log entry still said a correction was due after it had been made (n=1, low)
