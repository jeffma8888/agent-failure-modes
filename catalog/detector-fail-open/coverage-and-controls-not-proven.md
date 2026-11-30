# The checker ran but its target coverage is unproven

[Catalog](../README.md) / [detector-fail-open](README.md) / coverage-and-controls-not-proven

**Go here if:** A successful checker or recorder misses its target, scans the wrong baseline, includes excluded files or ignores required history.

**Rule:** Prove intended checker scope with explicit baseline, collected-target and per-observation evidence plus known-bad and known-good controls; require known events to be observed, distinguish empty results from failed collection and scan the full publishable range before accepting silence.

14 incidents, 21 occurrences. Ordered by occurrences, then severity, then id.

## Incidents

### [INC-0675](../../incidents/INC-0675-a-leak-scanner-reported-clean-after-an-option-was-mistaken-f.md) - A leak scanner reported clean after an option was mistaken for a nonexistent scan root
- occurrences 4, severity medium, status fixed
- **Signature:** A scanner exits zero and reports clean for a nonexistent root after examining zero files and loading zero private rules.
- **Rule:** Reject unknown flags, nonexistent scan roots and zero-file scans; report the examined file count and loaded rule count before accepting a clean safety gate.
- **Recurrences:**
  - 2026-11-27 - A pre-commit scan reported no hits after reading an empty diff even though three paths had changed. The preceding diff summary exposed the zero coverage; the follow-up rule required an input count before trusting a clean scan.
  - 2026-11-29 - A quotation check reported a miss when the raw file containing the quotation was outside the checked page set. The lead read the failure and did not send it to the author as a defect.
  - 2026-11-29 - Given file names that do not exist, a lead's quotation checker printed a note for each missing file and continued, and reported three quotations as not found. Rule restated: a missing input stops a checker; it does not print a note and continue.

### [INC-0718](../../incidents/INC-0718-a-search-behind-an-absence-statement-covered-fewer-pages-of.md) - A search behind an absence statement covered fewer pages of a section than the site's sitemap lists
- occurrences 4, severity low, status open
- **Signature:** An absence statement names the pages it searched, and the site's sitemap or full navigation lists more pages in that section than the statement searched.
- **Rule:** Before saying a product does not document something, take the list of its pages from the site's sitemap or full navigation, not from the links on one page, and state the number of pages searched against the number that exist.
- **Recurrences:**
  - 2026-11-29 - A lead's own fetch list took the pages outside the documentation section from a reviewer's wording, three pages plus an index fetched for another finding, where the author's sitemap listing has six; the lead fetched the other two after the report.
  - 2026-11-29 - An earlier audit missed functions that a reviewer found by listing a product's pages from its sitemap; the reviewer reported it among its own learnings.
  - 2026-11-29 - The lead's absence check for a statement over two products took its page list from the sitemap of one, 25 pages, and not the other, 63; a cross-model reviewer listing both products' pages from their sitemaps found that one of the two documents related functions on pages nobody had listed.

### [INC-0691](../../incidents/INC-0691-whole-draft-duplicate-queries-missed-three-precedents-that-s.md) - Whole-draft duplicate queries missed three precedents that shorter symptom queries and bounded reads found
- occurrences 2, severity low, status mitigated
- **Signature:** Whole-draft duplicate queries produce noisy hits; short queries about the mechanism and targeted catalog reads identify closer precedents.
- **Rule:** Search for duplicates once per mechanism using short symptom wording rather than the whole draft, and read the plausible catalog matches before deciding that no precedent exists.
- **Recurrences:**
  - 2026-11-29 - A curator's whole-phrase duplicate searches returned off-topic candidates, and short symptom searches found the neighbouring records. Rule restated: search duplicates by short symptom phrases as well as by the whole title.

### [INC-0596](../../incidents/INC-0596-an-observer-recorded-zero-denied-connects-while-it-also-miss.md) - An observer recorded zero denied connects while it also missed the server's database connect, so zero denied proved nothing
- occurrences 1, severity high, status mitigated
- **Signature:** A monitor reports zero violations and zero of an event that must occur.
- **Rule:** Before trusting a zero-violations monitor, require a positive control: a known event it must record in the process that makes it.

### [INC-0037](../../incidents/INC-0037-a-liveness-check-built-on-a-process-table-grep-counts-itself.md) - A liveness check built on a process-table grep counts itself
- occurrences 1, severity medium, status fixed
- **Signature:** A 'something is running' check is never false. The measured count is exactly one more than the truth, and it reads one at moments when you know for certain that nothing is running.
- **Rule:** A process-table grep counts itself - the measuring command's arguments contain the search term, so a 'something is running' check is never false. Use a matcher that excludes its own process, and prove any busy/idle check TWO-SIDED: zero when nothing runs, non-zero with one known worker. A check never seen returning false has not been tested.

### [INC-0069](../../incidents/INC-0069-a-gate-compared-the-candidate-commit-with-itself-because-a-l.md) - A gate compared the candidate commit with itself because a local clone redefines the remote-tracking ref
- occurrences 1, severity medium, status mitigated
- **Signature:** A check diffs against the main branch of the remote, and it runs in a fresh clone of a local checkout rather than of the real remote.
- **Rule:** A check that runs inside a clone must not rely on remote-tracking refs. State the baseline commit explicitly, and reproduce the ref topology in a scratch repo before trusting the check.

### [INC-0140](../../incidents/INC-0140-a-known-red-was-listed-before-checking-the-scan-roots-of-the.md) - A known red was listed before checking the scan roots of the hygiene rule that raised it
- occurrences 1, severity medium, status fixed
- **Signature:** A finding is recorded as a known failure without confirming the rule scans that file.
- **Rule:** Confirm a rule scope before reporting its finding.

### [INC-0186](../../incidents/INC-0186-a-per-root-checker-summary-undercounted-edges.md) - A per-root checker summary undercounted edges
- occurrences 1, severity medium, status fixed
- **Signature:** The summary showed fewer edges than the manifests hold.
- **Rule:** Derive the marker set from the manifests, not from a per-root summary.

### [INC-0215](../../incidents/INC-0215-a-commit-skipped-the-machine-wide-pre-commit-scanner.md) - A commit skipped the machine-wide pre-commit scanner
- occurrences 1, severity medium, status fixed
- **Signature:** The scanner never ran.
- **Rule:** Never override the hook path; if it happens, amend with hooks on right away

### [INC-0292](../../incidents/INC-0292-a-snapshot-recorder-that-finished-was-taken-as-proof-it-had.md) - A snapshot recorder that finished was taken as proof it had collected
- occurrences 1, severity medium, status fixed
- **Signature:** A recorder reached its completion message while observations were missing.
- **Rule:** Completion is not collection; require per-observation status and distinguish empty from failed

### [INC-0372](../../incidents/INC-0372-a-test-run-s-command-line-exclusion-flag-did-not-take-effect.md) - A test run's command-line exclusion flag did not take effect, so excluded cases ran and called the package manager
- occurrences 1, severity medium, status fixed
- **Signature:** Cases that were meant to be excluded from a run executed anyway.
- **Rule:** List the collected files before a filtered run and stop if any excluded file is still collected

### [INC-0504](../../incidents/INC-0504-a-branch-scrubbed-a-local-path-in-a-later-commit-and-a-range.md) - A branch scrubbed a local path in a later commit, and a range scan found it still in history
- occurrences 1, severity low, status mitigated
- **Signature:** The final tree passes a leak scan, and a scan of every commit of the range does not.
- **Rule:** Scan every commit of a range, not only the final tree, before merging anything that will be pushed; a scrub in a later commit does not clean history.

### [INC-0725](../../incidents/INC-0725-an-absence-sentence-searched-on-one-section-would-have-overs.md) - An absence sentence searched on one section would have overstated a gap: pages it names carry hits outside its qualifier
- occurrences 1, severity low, status mitigated
- **Signature:** An absence statement is scoped by a qualifier, and a search of the other pages the statement names, such as a product tier page or a plugin index, returns hits.
- **Rule:** Search every page an absence sentence names, not only the documentation section, and write into the sentence the hits its qualifier leaves out; a qualifier that keeps the sentence true does not excuse leaving the hits unsaid.

### [INC-0738](../../incidents/INC-0738-a-prior-record-was-read-but-not-compared-with-a-relevant-dra.md) - A prior record was read but not compared with a relevant draft
- occurrences 1, severity low, status open
- **Signature:** A final duplicate check lists, well below its first results, a record whose page had already been read without being tested against the item being checked.
- **Rule:** Before deciding that an item is new, compare each prior record you have read with every item it could cover.
