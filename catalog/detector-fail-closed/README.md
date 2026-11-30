# detector-fail-closed

[Catalog](../README.md) / detector-fail-closed

A monitor or check fires when it should not: it reports a correct artifact as broken, an honest quote as fabricated, a live process as dead. The accusation is specific and plausible, so the natural response is to repair the artifact - which is the destructive direction.

**Ask:** Before acting on this check's accusation, have you verified the ACCUSATION against the primary source - and could the check's own normalisation, base path or parser be the thing that disagrees?

**You are probably here if:** A check, scanner, lint or guard accuses an artifact you can see is correct: the quote is on the page, the file never ships, the bytes match main.

19 incidents filed here (34 occurrences); 5 more filed elsewhere are also tagged detector-fail-closed.

## Incidents

This class has no topics, so this node is the leaf. Ordered by occurrences, then severity, then id.

### [INC-0684](../../incidents/INC-0684-whole-file-checks-mistook-rows-outside-the-target-section-fo.md) - Whole-file checks mistook rows outside the target section for evidence
- occurrences 10, severity medium, status mitigated
- **Signature:** A check intended for one table parses or counts the whole document; a legend or a second table matches the same pattern.
- **Rule:** Bound each parser, assertion, or count to its intended section before matching entries; test that an identical row elsewhere has no effect, and inspect sibling checks for the same fault when it is found.
- **Recurrences:**
  - 2026-11-29 - A brief generator checked a whole review for model names even though the reviewer model appears in its first line. The assertion was moved to the replacement texts consumed by the brief.
  - 2026-11-29 - A brief generator used a fixed character window as a section boundary and found one false hit in the next section. Reading the output and markup caught it; the generator now uses the page headings as boundaries.
  - 2026-11-29 - A check meant for added log lines scanned the whole file. An older entry quoted a matching pattern, so the assertion stopped the script before it wrote anything.
  - 2026-11-29 - A check required a status word on every line citing a page instead of only where the feature was credited. The lead read the failure before reporting anything; the final checks passed.
  - 2026-11-29 - A check that counted a corrected quotation anywhere in the file failed, because the only line still holding it is the new log row that records the words removed, which the lead's own ruling requires to be there.
  - 2026-11-29 - A dry-run lookup searched a whole log for a row id also used in an earlier table. Rule restated: look a row up inside its own table.
  - 2026-11-29 - A review-brief generator used a phrase that matched the document body and a quotation in its review log. The uniqueness assertion stopped the script before it wrote anything; the anchor was then restricted to the start of a line.
  - 2026-11-29 - A whole-file check keyed rows by number, so another table with the same numbers overwrote the target rows in the check. Comparing the assertion with the file showed that the reported change had not occurred.
  - 2026-11-29 - In an authoring run, a log row first wrote the bracketed blocking tag in prose, which would have raised the count of labels in the file from one to two. The input lists a done-check on the label count among the author's checks. Rule here: never write a counted tag in log prose.

### [INC-0552](../../incidents/INC-0552-the-walker-helper-produced-two-provisional-mismatches-of-its.md) - The walker helper produced two provisional mismatches of its own, which it traced and corrected append-only before any defect was filed
- occurrences 4, severity low, status mitigated
- **Signature:** A walk check reports a mismatch that comes from the helper expectation, not from the product.
- **Rule:** Trace a provisional mismatch to its expectation before filing a defect, and correct it append-only with evidence.
- **Recurrences:**
  - 2026-11-29 - A correction check failed because its pattern was case-sensitive at the start of a sentence. The lead read the provisional mismatch and did not send it to the author as a defect.
  - 2026-11-29 - A correction check missed two names because the log entry used shortened forms. The lead read the provisional mismatch and did not send it to the author as a defect.
  - 2026-11-29 - A lead's quotation checker reported a citation as on another page: it looked for the source number within 160 characters before the quotation, and the sentence was longer. The input lists reading each non-plain match before accepting it. Rule restated: read every non-match before reporting a defect.

### [INC-0653](../../incidents/INC-0653-case-insensitive-machine-path-detection-falsely-flagged-publ.md) - Case-insensitive machine-path detection falsely flagged public API user URLs
- occurrences 3, severity low, status mitigated
- **Signature:** A case-insensitive private-path prefix pattern matches a lowercase user-resource segment in a public API URL.
- **Rule:** Keep filesystem-prefix patterns case-sensitive and separate them from case-insensitive personal-name patterns; review matched context to distinguish a public URL segment from a machine-local path.
- **Recurrences:**
  - 2026-11-26 - In a requirements-document review, a case-insensitive scan for a company name matched an ordinary word. Reading each hit showed no leak, and the reviewer caught it before any finding was reported; every scan hit is read before it is reported.
  - 2026-11-29 - A provenance search flagged an ordinary word that was also on its pattern list. The command stopped before reaching the output file; examine each hit in context before treating it as a leak.

### [INC-0052](../../incidents/INC-0052-a-hygiene-rule-written-against-surface-syntax-rejects-valid.md) - A hygiene rule written against surface syntax rejects valid cases; enforce the property at the boundary where it happens
- occurrences 2, severity low, status fixed
- **Signature:** A rule meant to guarantee a behaviour (no network calls) is phrased as a ban on a syntactic form (no URL literals), and the code under test legitimately handles that form.
- **Rule:** Enforce a property where it happens (the network boundary), not by banning the syntax that usually precedes it. Before adopting a hygiene rule, run it against the features the project must test and ask what valid input it would reject.
- **Recurrences:**
  - 2026-11-29 - A correction checker banned bare addresses in a handoff line. The addresses were valid and needed because the receiving document uses different source references. The failure was read before any defect was reported.

### [INC-0032](../../incidents/INC-0032-removing-a-veto-exposes-the-broken-classifier-it-was-masking.md) - Removing a veto exposes the broken classifier it was masking
- occurrences 1, severity high, status fixed
- **Signature:** You remove a blocking aggregate gate expecting a flood of passes, and get a small number of confident, specific refusals instead. Each surviving refusal is individually plausible and quotable - which is exactly why you believe it.
- **Rule:** A blocking gate upstream of a classifier hides that classifier's errors, so removing the gate does not create the refusals you then see - it reveals them. Treat the first batch of refusals after unblocking as unverified, hand-check them against the primary source, and re-run the repaired check over the historical verdicts before letting any of them stand.

### [INC-0033](../../incidents/INC-0033-one-normaliser-is-not-enough-if-it-maps-the-two-sides-into-d.md) - One normaliser is not enough if it maps the two sides into different conventions
- occurrences 1, severity high, status fixed
- **Signature:** A checker reports that a string is absent from a document where you can see it with your own eyes. The near-miss it prints is a clean prefix or suffix of the real text, or differs from it only in whitespace or punctuation.
- **Rule:** One normaliser on both sides is not enough - it must map both sides into the SAME convention. A rule right for one input (tags become spaces) is corruption on an input that never had tags. Prove a comparison with a known-GOOD pair as well as a known-bad one, and when a checker accuses an artifact you can see is correct, suspect the checker: a fail-closed defect points at a destructive repair.

The 13 entries below are listed by title only so this node stays under 12 KB. Open the page, or run `python3 tools/afm.py show INC-XXXX`, for its signature and rule.

- [INC-0034](../../incidents/INC-0034-a-malformed-item-aborts-the-per-item-pass-and-the-crash-rein.md) - A malformed item aborts the per-item pass, and the crash reinstates the veto wearing a traceback (n=1, medium)
- [INC-0040](../../incidents/INC-0040-a-guard-that-asserts-a-lifecycle-stage-fails-at-exactly-the.md) - A guard that asserts a lifecycle stage fails at exactly the moment it was written to protect (n=1, medium)
- [INC-0238](../../incidents/INC-0238-a-leak-scanner-matched-part-of-a-generated-name-and-blocked.md) - A leak scanner matched part of a generated name and blocked uploads (n=1, medium)
- [INC-0327](../../incidents/INC-0327-a-marker-checker-matched-a-bare-word-and-pushed-authors-to-a.md) - A marker checker matched a bare word and pushed authors to a workaround (n=1, medium)
- [INC-0569](../../incidents/INC-0569-denying-unexplained-loopback-connects-in-an-egress-observer.md) - Denying unexplained loopback connects in an egress observer broke the app, and the agent stopped instead of widening (n=1, medium)
- [INC-0366](../../incidents/INC-0366-a-walk-checklist-attached-another-request-variant-s-clause-t.md) - A walk checklist attached another request variant's clause to the keyless request, so a correct response read as a failure (n=1, low)
- [INC-0371](../../incidents/INC-0371-a-byte-count-compare-at-the-exact-old-length-reported-end-of.md) - A byte-count compare at the exact old length reported end of file on a prefix that matched (n=1, low)
- [INC-0462](../../incidents/INC-0462-an-identity-guard-compared-to-a-plain-address-while-the-data.md) - An identity guard compared to a plain address while the database cast rendered the address with a mask, so it could never pass, and a silent catch hid which check failed (n=1, low)
- [INC-0479](../../incidents/INC-0479-a-leak-scanner-that-walked-the-working-directory-reported-an.md) - A leak scanner that walked the working directory reported an ignored local file, and the push gate blocked on a file that never ships (n=1, low)
- [INC-0564](../../incidents/INC-0564-a-merge-check-rejected-a-generated-migration-for-whitespace.md) - A merge check rejected a generated migration for whitespace that every earlier generated migration also had (n=1, low)
- [INC-0693](../../incidents/INC-0693-a-folder-watcher-set-to-detect-teammates-checkpoint-files-fi.md) - A folder watcher set to detect teammates' checkpoint files fired three times on its owner's own writes to the same folder (n=1, low)
- [INC-0719](../../incidents/INC-0719-a-quotation-checker-assumed-one-based-line-numbers-in-a-save.md) - A quotation checker assumed one-based line numbers in a saved change ledger that numbers lines from zero (n=1, low)
- [INC-0736](../../incidents/INC-0736-a-short-quotation-threw-a-quotation-checker-s-delimiter-pair.md) - A short quotation threw a quotation checker's delimiter pairing out of sync (n=1, low)

## Also tagged detector-fail-closed

5 incidents filed under another home class also carry this class. Listed by the node where they live:

- [detector-fail-open/wrong-parser-or-pattern](../detector-fail-open/wrong-parser-or-pattern.md): INC-0029
- [false-green/test-cannot-see-the-defect](../false-green/test-cannot-see-the-defect.md): INC-0438
- [observability/missing-or-unverifiable-receipts](../observability/missing-or-unverifiable-receipts.md): INC-0144
- [spec-and-scope/records-drift-or-lose-provenance](../spec-and-scope/records-drift-or-lose-provenance.md): INC-0659
- [tooling-paths/tool-defaults-not-target](../tooling-paths/tool-defaults-not-target.md): INC-0072
