# The brief or plan left a gap the worker fell through

[Catalog](../README.md) / [delegation](README.md) / brief-or-plan-left-a-gap

**Go here if:** A worker scaffolded a loop a clause did not name, edited a file the brief never listed, stopped on an undefined term, got another role's template line, or hit a prerequisite the audit missed

**Rule:** Close every hatch by name: forbid each escape route inline in one clause, list the only files a job may touch, define every term an independence rule uses, keep one template per role, derive dependency edges from what each file actually needs, and run a red check before the build agent starts.

11 incidents, 15 occurrences. Ordered by occurrences, then severity, then id.

## Incidents

### [INC-0098](../../incidents/INC-0098-an-acyclic-declared-dependency-graph-hid-producer-rows-that.md) - An acyclic declared dependency graph hid producer rows that an acceptance file needed
- occurrences 3, severity medium, status fixed
- **Signature:** The dependency graph validates, yet an acceptance file needs a row that is not listed.
- **Rule:** An acyclic graph is necessary but not sufficient; derive edges from what each file requires.
- **Recurrences:**
  - 2026-11-27 - A story-to-specification map missed a dependency for a second client and then assigned a neighboring story by proximity. Rerunning the map and reading each pair against the acceptance text exposed the errors; derive each edge from the behavior the row actually promises.
  - 2026-11-27 - Two passes of a plan's dependency audit checked only that each story reaches the document specifying its surface, not the earlier story implementing the path its own test runs; the third pass found eight stories whose tests could only pass vacuously.

### [INC-0678](../../incidents/INC-0678-a-per-row-prerequisite-sweep-read-acceptance-cells-and-exit.md) - A per-row prerequisite sweep read acceptance cells and exit tests but not the section that assigns each row its test level
- occurrences 3, severity medium, status mitigated
- **Signature:** A plan audit says every row reaches its prerequisites, yet a separate section of the same document (a verification or test-level section) assigns some rows to an environment they do not depend on.
- **Rule:** Before sweeping a per-row property, list every place the document makes that kind of promise about a row (acceptance, exit tests, verification or test-level assignments) and sweep all of them; read each row together with the test level the document assigns to it.
- **Recurrences:**
  - 2026-11-29 - A plan reviewer's audit of which tests must depend on the installed stack read a verification table's evidence column and missed a test named in its column of steps to run there; the author, applying the repairs, listed it as a candidate it had not fixed. Audit the run column on its own.
  - 2026-11-29 - A plan reviewer, having corrected from a verification table's evidence column to its column of steps a reviewer runs, treated that second column as the whole assignment; a third column names a case neither of the others assigns to any test. Reconciling all three with the exit tests exposed it.

### [INC-0016](../../incidents/INC-0016-anti-delegation-clause-must-forbid-scaffold-a-loop-too.md) - Anti-delegation clause must forbid 'scaffold a loop' too
- occurrences 1, severity high, status mitigated
- **Signature:** A subagent instructed to do work returns quickly and successfully, but the expected output file is empty or missing. Meanwhile a new nested loop or a prd.json / prompt.md scaffold appears alongside.
- **Rule:** A subagent reads 'do not spawn a nested agent' literally. Forbid every escape hatch by name in the SAME clause: nested agents, scaffolding a loop, writing prd/prompt/progress files, launching detached processes, handing off to a future iteration. Include the clause INLINE, not by reference. Kill an unauthorized loop by removing its required input, not just its pid.

### [INC-0087](../../incidents/INC-0087-an-import-level-audit-missed-helper-calls-that-needed-a-late.md) - An import-level audit missed helper calls that needed a later row, and only the engineer stop rule caught it
- occurrences 1, severity medium, status fixed
- **Signature:** A helper call such as a registered-resource lookup needs a feature delivered by a later row.
- **Rule:** Pair static audits with a stop rule so an engineer halts when a call needs later-row behavior.

### [INC-0135](../../incidents/INC-0135-a-qa-template-line-pasted-into-an-engineer-task-contradicted.md) - A QA-template line pasted into an engineer task contradicted the engineer commit duty
- occurrences 1, severity medium, status fixed
- **Signature:** A task carries an instruction from another role template.
- **Rule:** One template per role.

### [INC-0298](../../incidents/INC-0298-harness-and-ownership-defects-were-left-for-the-build-agent.md) - Harness and ownership defects were left for the build agent to find
- occurrences 1, severity medium, status fixed
- **Signature:** Defects unrelated to the product were found only after the build started.
- **Rule:** Run a red check before the build agent starts and classify each first failure

### [INC-0331](../../incidents/INC-0331-a-job-edited-a-file-outside-its-brief.md) - A job edited a file outside its brief
- occurrences 1, severity medium, status fixed
- **Signature:** A commit changed a file the brief never named.
- **Rule:** Name the only files a job may touch, and check the diff file list on landing

### [INC-0507](../../incidents/INC-0507-an-independence-rule-did-not-say-what-counts-as-an-agent-or.md) - An independence rule did not say what counts as an agent or as a part, and four of nine parallel slices stopped at once
- occurrences 1, severity medium, status mitigated
- **Signature:** A rule says to stop if you authored or reviewed any part, and different agents read part and agent differently.
- **Rule:** Define independence per agent instance, and name which artifacts block (wrote the test or judged its cases) and which only need disclosure (inventories, citation audits).

### [INC-0644](../../incidents/INC-0644-a-brief-said-a-code-block-must-be-byte-identical-to-its-modu.md) - A brief said a code block must be byte-identical to its module, and the teammate planned to rename the checker's divider so the tests would sit in the document and still pass
- occurrences 1, severity low, status mitigated
- **Signature:** A worker proposes moving or renaming a marker that a verifier uses to decide what it compares, to satisfy a requirement worded more loosely than the verifier.
- **Rule:** State every equality or done-check in the checker's own terms (what is compared, up to which marker); treat a plan to move or rename a checker's anchor so output passes as a red flag to stop and ask, not a compatibility detail.

### [INC-0696](../../incidents/INC-0696-a-review-brief-went-out-before-the-author-s-lost-report-was.md) - A review brief went out before the author's lost report was recovered, and six open questions reached the reviewer as an addendum after it had started
- occurrences 1, severity low, status mitigated
- **Signature:** A reviewer's brief goes out while the author's report is still missing, and the report, when it arrives, lists open questions the brief does not cover.
- **Rule:** Recover the author's report and include its open questions before sending the next reviewer's brief.

### [INC-0735](../../incidents/INC-0735-a-revision-brief-assumed-the-answer-to-the-question-it-assig.md) - A revision brief assumed the answer to the question it assigned
- occurrences 1, severity low, status open
- **Signature:** A brief asks an author to establish whether a claim holds and also presents the claim as a premise.
- **Rule:** When a brief asks a teammate to verify a claim, state only what is known and ask the question without asserting its answer as a premise.
