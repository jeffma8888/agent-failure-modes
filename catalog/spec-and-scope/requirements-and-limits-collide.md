# Requirements, units, or hard limits cannot hold together

[Catalog](../README.md) / [spec-and-scope](README.md) / requirements-and-limits-collide

**Go here if:** A duration exceeds its cap, a count has no unit, a complete identity cannot fit the transport, or a validator rejects a value its producer must emit.

**Rule:** Check all requirements together on explicit units and edge cases before signing, including dependency contracts, hard size limits, producer-consumer compatibility, and final-step rounding.

16 incidents, 32 occurrences. Ordered by occurrences, then severity, then id.

## Incidents

### [INC-0127](../../incidents/INC-0127-a-document-already-at-its-hard-size-cap-had-no-room-for-the.md) - A document already at its hard size cap had no room for the next transcription, so the cap was met only after editing
- occurrences 13, severity medium, status fixed
- **Signature:** An edit is made first and the size cap is discovered afterward.
- **Rule:** Plan against a hard cap before the edit, not after.
- **Recurrences:**
  - 2026-11-26 - A design document's first five sections used 69 KB of a 70 KB cap before the tail sections existed, forcing about 6 KB of trims over 70 exact-match edits; the skeleton had no per-section byte budget. A template check left to the end also found six sections missing a required table.
  - 2026-11-27 - A set of thirteen revisions consumed about 5,500 of the 5,548 bytes remaining under a document cap. Repeated byte counts showed that prose had to be trimmed five times during the work instead of budgeting trims first.
  - 2026-11-27 - Three sections exceeded byte allowances set in a capped document outline. A fill helper exposed the overruns; the follow-up rule required measuring each completed section against its allowance.
  - 2026-11-29 - A candidate status line for a byte-capped notes file was 25 bytes over the cap; the assertion before the write stopped it. The input marks it as a repeat of two earlier cases.
  - 2026-11-29 - A curator's recurrence note written unmeasured came out at 304 characters, over its limit, and three replacement drafts were also over (302, 316, 303). After the first, the edit script was changed to measure in a first pass and write only if everything fits.
  - 2026-11-29 - A new status line for a byte-capped document was written without measuring it against the cap first. A budget assertion placed before the first write stopped the script, 11 bytes over; one retry. Rule: measure any text bound for a capped document before writing it.
  - 2026-11-29 - A status line for a byte-capped notes file was again written without measuring it first. The budget assertion stopped the script 13 bytes over the cap before any write; one retry. The assert-before-first-write rule held; measure capped text before writing it.
  - 2026-11-29 - For the third time, a status line for a byte-capped notes file was drafted without measuring it. It looked shorter but was two bytes over; the assertion before the first write stopped it, and the retry measured first. Rule: print the size against the cap in a first pass and write only in a second.
  - 2026-11-29 - In a cross-review, two drafted notes measured over a 300-character limit, at 316 and 321. The input lists the curator's own measuring among its checks. Rule: measure a note when writing it.
  - 2026-11-29 - In a cross-review, two drafted texts were over their limits, 304 of 300 characters and 127 of 126, and were shortened before writing. The input lists measuring among the curator's own checks.
  - 2026-11-29 - One of a curator's recurrence notes was 304 characters against a limit of 300. The input lists the validator among the curator's checks, without saying which slip it exposed. Rule: measure a note's length when writing it.
  - 2026-11-29 - Seven of a curator's recurrence notes were over the 300-character limit in the first draft and were trimmed in three passes; in the last pass a one-word addition pushed a note to 301, and re-measuring after that edit caught it. Rule here: measure after every edit, including a one-word one.

### [INC-0650](../../incidents/INC-0650-an-options-comparison-applied-the-same-hard-constraint-at-di.md) - An options comparison applied the same hard constraint at different severities
- occurrences 4, severity medium, status fixed
- **Signature:** The same disqualifying condition is blocking for one alternative and advisory for others; a limitation shared by all alternatives is presented as uniquely blocking.
- **Rule:** Write each decision invariant once, apply the same severity to every option that shares its condition, and never label a disadvantage common to all options as uniquely blocking; recompute verdicts after corrections.
- **Recurrences:**
  - 2026-11-26 - A requirements document's option set listed a con shared by every option under only one of them; a second-model reviewer flagged it.
  - 2026-11-26 - Retagging an elimination to cite a requirement left two options citing one requirement with different tags; the author flagged the pair to the reviewer. Same-condition-same-tag applies to requirements as well as invariants, with the differing condition stated in both cons.
  - 2026-11-26 - While downgrading over-aggressive eliminations in a design document, one option that an approved top-priority requirement rules out was left viable: the requirement was not re-applied to every viable option after the retag. A reviewer's re-verification caught it.

### [INC-0655](../../incidents/INC-0655-a-delegation-brief-contained-examples-forbidden-by-its-own-r.md) - A delegation brief contained examples forbidden by its own rule
- occurrences 2, severity low, status mitigated
- **Signature:** A teammate brief bans personal names while its own background section includes personal names.
- **Rule:** Before issuing a delegation brief, apply every prohibition and formatting check in it to the entire brief itself, including context and examples; remove contradictions before a teammate receives them.
- **Recurrences:**
  - 2026-11-29 - A brief generator included the two-word phrase its own final check forbids. The final assertion caught it before the generated brief was sent.

### [INC-0071](../../incidents/INC-0071-a-plan-claimed-minutes-denominated-stage-times-fit-inside-a.md) - A plan claimed minutes-denominated stage times fit inside a cap stated in seconds
- occurrences 1, severity medium, status mitigated
- **Signature:** A budget in one unit is compared with an estimate in another, and the document states that one fits inside the other.
- **Rule:** Convert every budget and estimate to one unit before writing that one fits inside the other.

### [INC-0102](../../incidents/INC-0102-a-success-control-that-forbade-every-connection-pinned-an-im.md) - A success control that forbade every connection pinned an implementation from before a later startup step that must connect
- occurrences 1, severity medium, status fixed
- **Signature:** A control test forbids all connections while a later row adds a startup step that connects.
- **Rule:** Write prohibitions against the full startup contract, not the current implementation.

### [INC-0189](../../incidents/INC-0189-an-override-was-written-without-reading-the-dependent-declar.md) - An override was written without reading the dependent declared range
- occurrences 1, severity medium, status fixed
- **Signature:** An override landed outside the range the dependent declares.
- **Rule:** Read the dependent declared range in the registry before writing an override; an out of range override needs a direct probe of the code path

### [INC-0334](../../incidents/INC-0334-a-bare-number-beside-a-time-threshold-invited-a-unit-misread.md) - A bare number beside a time threshold invited a unit misread
- occurrences 1, severity medium, status fixed
- **Signature:** A count was readable as seconds because the cell had no unit.
- **Rule:** Put units in every numeric cell that sits near a time threshold

### [INC-0352](../../incidents/INC-0352-a-size-limit-on-each-transported-record-and-a-full-identity.md) - A size limit on each transported record and a full-identity requirement were specified together with no framing
- occurrences 1, severity medium, status fixed
- **Signature:** A timing spec required every record to fit 512 bytes and to carry full file and case identity, and a long path could not satisfy both.
- **Rule:** When a transport limit and a completeness requirement meet, specify the framing and reconstruction, and test with long and non-ASCII identities

### [INC-0669](../../incidents/INC-0669-sections-of-one-design-document-contradicted-each-other-on-a.md) - Sections of one design document contradicted each other on a terminal state, a durability promise and a component's access
- occurrences 1, severity medium, status fixed
- **Signature:** One cause maps to different terminal states in a diagram and a table, or one section promises a property that a procedure in another section can break.
- **Rule:** Before submitting a design document, search every state name and every durability, deletion or restore claim across all sections and reconcile them to one terminal state per cause; re-read each sentence copied from research against the decisions already made.

### [INC-0424](../../incidents/INC-0424-a-captions-upload-relation-in-a-spec-would-have-added-a-medi.md) - A captions upload relation in a spec would have added a media referrer to a collection defined as image-only
- occurrences 1, severity low, status fixed
- **Signature:** A relation targeted a collection that does not accept its content.
- **Rule:** Before adding a relation to a shared collection, check what the collection holds and which referrer lists it joins; defer and record a gap if it does not fit

### [INC-0428](../../incidents/INC-0428-a-supersession-marker-was-deferred-to-each-row-s-activation.md) - A supersession marker was deferred to each row's activation because writing it now would trip the freeze test
- occurrences 1, severity low, status fixed
- **Signature:** A control write was due while a freeze condition forbade control changes.
- **Rule:** Defer a marker or registry change that would trip an active freeze test to the activation step, and name the approval it will cite

### [INC-0430](../../incidents/INC-0430-a-route-validator-rejected-a-width-that-the-generator-was-re.md) - A route validator rejected a width that the generator was required to emit
- occurrences 1, severity low, status fixed
- **Signature:** A consumer refused a value that its own producer was required to emit.
- **Rule:** Check every producer output against every consumer validator before signing a design, with a control for the edge output and for each refused value

### [INC-0441](../../incidents/INC-0441-a-geometry-spec-s-rounded-intermediate-broke-a-test-toleranc.md) - A geometry spec's rounded intermediate broke a test tolerance, caught by independent arithmetic
- occurrences 1, severity low, status fixed
- **Signature:** A spec's numbers did not meet the test tolerance they were written for.
- **Rule:** Recompute spec geometry independently against the oracle tolerance, round at the last step, and never loosen the oracle

### [INC-0572](../../incidents/INC-0572-a-brief-said-one-sorted-line-for-a-root-with-two-specs-which.md) - A brief said one sorted line for a root with two specs, which could be read two ways
- occurrences 1, severity low, status mitigated
- **Signature:** A count in a brief does not say what it counts.
- **Rule:** When a brief and a file header disagree on a count, ask for the unit before editing.

The 2 entries below are listed by title only so this node stays under 12 KB. Open the page, or run `python3 tools/afm.py show INC-XXXX`, for its signature and rule.

- [INC-0670](../../incidents/INC-0670-a-blocking-tag-was-attached-to-a-sub-variant-that-was-not-a.md) - A blocking tag was attached to a sub-variant that was not a listed option, so a viable option read as blocked and an unlisted variant read as eliminated (n=1, low)
- [INC-0682](../../incidents/INC-0682-a-plan-s-milestone-estimates-contradicted-the-delivery-rate.md) - A plan's milestone estimates contradicted the delivery rate the same plan states (n=1, low)
