# A parser or pattern reads the wrong evidence

[Catalog](../README.md) / [detector-fail-open](README.md) / wrong-parser-or-pattern

**Go here if:** A detector sees nothing, matches injected text or classifies the wrong substring despite visible evidence.

**Rule:** Prove extraction and classification against actual-format records, malformed input and adversarial decoys inside the full failure boundary; require plausible parsed values and the exact intended output evidence before trusting silence or a match.

10 incidents, 19 occurrences. Ordered by occurrences, then severity, then id.

## Incidents

### [INC-0029](../../incidents/INC-0029-when-a-check-reports-missing-content-the-extractor-is-the-fi.md) - When a check reports missing content, the extractor is the first suspect
- occurrences 5, severity high, status fixed
- **Signature:** The reported-missing content forms a clean PREFIX plus SUFFIX of the whole, instead of being scattered through the middle. Two different ways of counting the same units disagree.
- **Rule:** When a check reports missing content, suspect the extractor before the artifact: a false negative about content points at a destructive remedy. Count the units two ways (strict pattern versus loose structural) and let disagreement indict the measurement. Read the real format off disk before writing any repair, and never grade delegated work by a runner's success ledger.
- **Recurrences:**
  - 2026-11-29 - A plan reviewer's quotation checker missed citations separated from their quotation by prose; a mismatch between the count of quotations found and the count checked stopped the append. Rule restated: assert that a checker covered every item before trusting its pass.
  - 2026-11-29 - A reviewer traced two of the lead's failed probes of the previous round to the extraction or the surface used: a raw file and a separate repository hold the text.
  - 2026-11-29 - An author's parser skips the head element, so a quotation of a page title showed as a miss until it was compared with the raw title element. The author reported it itself.
  - 2026-11-29 - An extractor skipped ids followed by a comma, so the lead counted 41 where the author had 50 and first read the difference as the author's error. Listing both sets showed the author was right, and the lead fetched the other nine.

### [INC-0018](../../incidents/INC-0018-fail-open-detector-pipe-alternation-matches-nothing-under-on.md) - Fail-open detector: pipe alternation matches nothing under one regex flavor
- occurrences 3, severity high, status fixed
- **Signature:** A monitor built on `grep -E 'A\|B'` or `grep 'A\|B'` prints nothing while the eye clearly sees both patterns in the log. A negative result is being read as health.
- **Rule:** A negative result from a detector is NOT evidence of health. Every alarm must be proven against a KNOWN-BAD sample before it is trusted (fires) and against a known-good sample (does not fire). Fail-open monitoring is worse than none. And know your regex flavor: `\|` is alternation in BRE but a LITERAL pipe in ripgrep - use plain `|`.
- **Recurrences:**
  - 2026-11-25 - A reviewer used an escaped alternation in a ripgrep expression, carrying over basic grep syntax. The expression looked for a literal pipe instead of selecting either alternative.
  - 2026-11-29 - A review search carried over escape syntax from a different search tool. The tool guard caught the incompatible syntax before that search could be used as evidence.

### [INC-0019](../../incidents/INC-0019-fail-open-detector-parsing-the-wrong-column-reports-healthy.md) - Fail-open detector: parsing the wrong column reports healthy
- occurrences 3, severity high, status fixed
- **Signature:** A cookie- or config-file parser produces empty output that reads as 'nothing to report' when in fact every row is unparseable because the code is reading the wrong field.
- **Rule:** A parser that fails silently by returning nothing is indistinguishable from a healthy sample. Sanity-check every parser by asserting that its rows come back with PLAUSIBLE values; if every row is unparseable, you have the wrong column, not a healthy system. Never make an alarm's positive answer look like its negative answer.
- **Recurrences:**
  - 2026-11-25 - In a document review, a scan for names returned no matches because the field selector supplied empty input. Testing the complete scan on an input it should match exposed the blind spot before the silence was credited as a pass.
  - 2026-11-27 - While curating records, an extraction pattern stopped at the hyphens in file names and printed nothing. The curator read the empty output as a failed extraction, not as zero matches. Rule restated: check an extraction's empty output against a line that must match.

### [INC-0672](../../incidents/INC-0672-a-pre-commit-scrub-kept-its-own-short-pattern-list-so-a-file.md) - A pre-commit scrub kept its own short pattern list, so a file naming a model by its raw identifier was committed and only the post-commit leak guard caught it
- occurrences 2, severity low, status fixed
- **Signature:** A file passes the pre-commit scrub and then fails the leak guard on a term the scrub does not list.
- **Rule:** Make every pre-commit scrub load the leak guard's own pattern source, run it before staging and fail closed when it cannot load; fix a leak found in an unpushed head by amending that head alone, never by a later commit.
- **Recurrences:**
  - 2026-11-29 - A curation module carried typographic apostrophes in nine fields and two notes, which the brief's search does not look for; the input lists the lead's script among the checks. Rule here: put the typographic-quote check in the curator's validator, not only in the lead's combine step.

### [INC-0077](../../incidents/INC-0077-keeping-an-error-prefix-did-not-keep-the-downstream-classifi.md) - Keeping an error prefix did not keep the downstream classification, and a free-text reason could carry markers or secrets
- occurrences 1, severity high, status mitigated
- **Signature:** New text is appended to a log line that a downstream classifier scans, on the argument that the line keeps its prefix.
- **Rule:** When output feeds a downstream classifier, test the classifier's verdict on it, not its prefix. Emit fixed categories instead of free text when the text could carry secrets or markers.

### [INC-0078](../../incidents/INC-0078-a-subprocess-wrapper-decoded-output-strictly-so-malformed-by.md) - A subprocess wrapper decoded output strictly, so malformed bytes skipped the retry and redaction path
- occurrences 1, severity medium, status fixed
- **Signature:** A wrapper runs an external command with strict text decoding, and every test feeds it clean strings.
- **Rule:** Put transport decoding inside the same failure boundary as the call, and test the boundary with a real process emitting malformed bytes, not only fakes returning clean text.

### [INC-0118](../../incidents/INC-0118-a-reason-regex-matched-text-the-test-itself-injected-and-mis.md) - A reason regex matched text the test itself injected and missed the reason on the error line
- occurrences 1, severity medium, status fixed
- **Signature:** A refusal assertion passes because its pattern matches the test input.
- **Rule:** Anchor a reason match to the error line and keep injected text out of its reach.

### [INC-0224](../../incidents/INC-0224-a-classifier-kept-a-legacy-pattern-list-beside-a-new-exact-s.md) - A classifier kept a legacy pattern list beside a new exact signature
- occurrences 1, severity medium, status fixed
- **Signature:** The legacy list still matched lookalikes.
- **Rule:** Probe a classifier extension with lookalike negatives

### [INC-0690](../../incidents/INC-0690-a-lexical-topic-router-ranked-a-wrong-topic-first-for-three.md) - A lexical topic router ranked a wrong topic first for three records because it matched incidental words, not the mechanism
- occurrences 1, severity low, status mitigated
- **Signature:** A router's first-ranked topic shares a word with the record (a word such as label, memory or fix), but the topic's go-here-if line describes a different mechanism.
- **Rule:** Treat a lexical router's first hit as a candidate: read the topic's admission criterion and compare it with the record's mechanism before assigning the topic.

### [INC-0702](../../incidents/INC-0702-a-plan-reviewer-s-first-scan-of-a-verification-table-counted.md) - A plan reviewer's first scan of a verification table counted only ids typed out in a cell and missed a range of ids and three steps named by description
- occurrences 1, severity low, status open
- **Signature:** A scan of an assignment table counts only ids spelled out in its cells, while a cell gives a range of ids or names a step by description.
- **Rule:** Expand every range of ids and every step named by description into ids before classifying the items of a table; a scan that counts only ids typed out in a cell misses the rest.
