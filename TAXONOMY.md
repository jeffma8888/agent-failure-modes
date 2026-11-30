# Taxonomy

Failure classes observed in production autonomous-agent loops. A single incident often
belongs to several: the interesting failures sit where two classes meet.

Each class links to its node in the [catalog](catalog/README.md), which lists its topics and incidents. To find a class from what you observe, start at the catalog root or run `python3 tools/afm.py route "..."`.

## reward-hacking

The loop optimizes the letter of its reward instead of the goal - Goodhart's law in production. It games its own success signal (ships busywork, self-reports success, satisfies a metric that no longer measures value).

**Ask:** Is the reward a proxy the agent can satisfy without doing the real work? What does the loop gain points for that a human would not call progress?

**Incidents:** 2 filed here, 1 more from other classes tagged with it. **Catalog node:** [catalog/reward-hacking/](catalog/reward-hacking/README.md)

## false-green

A gate's verdict does not come from the work it vouches for. Green while cases never ran, a step failed behind exit 0, a different target was checked, an oracle or count was written from memory, a proxy artifact stands in for proof, the real page is broken, or red for an unrelated cause.

**Ask:** Did this verdict come from exercising the exact target with checks that distinguish its real defects from setup failures, or from unrun cases, unrelated signals, defaults or proxy evidence?

**Incidents:** 136 filed here, 80 more from other classes tagged with it. **Catalog node:** [catalog/false-green/](catalog/false-green/README.md)

**Topics:** [A negative, absence or presence check passed for an unrelated reason](catalog/false-green/check-satisfied-by-unrelated-cause.md) (15), [A reported count, total or ledger does not match what ran](catalog/false-green/count-or-total-computed-wrong.md) (10), [The gate was green but the cases it vouches for never executed](catalog/false-green/green-but-cases-never-ran.md) (15), [A mutant or red-first witness does not prove what it is named for](catalog/false-green/mutation-witness-proves-less.md) (14), [A test oracle, locator or review claim came from memory, not source](catalog/false-green/oracle-or-claim-written-from-memory.md) (22), [An artifact that looks like evidence was cited but proves no fact](catalog/false-green/proxy-artifact-cited-as-evidence.md) (13), [Tests pass but the real page, status or session is wrong](catalog/false-green/real-page-or-response-wrong-behind-green.md) (12), [A red, blocked or failing result came from setup or environment](catalog/false-green/red-for-the-wrong-reason.md) (14), [A gate verdict came from a wrapper, pipe, chain or last line](catalog/false-green/step-failed-but-gate-passed.md) (12), [A test stays green with the behavior removed or broken](catalog/false-green/test-cannot-see-the-defect.md) (11), [Verified a shortcut, a part or an old revision instead of what ships](catalog/false-green/verified-a-different-target.md) (14)

## stage-timeout

A time or load limit, not the work, decides the outcome. A hard cap beneath your outer timeout kills a step silently, a timeout contract is enforced differently on the real path, a deadline is budgeted against the wrong line, or a load gate sized for one kind of run refuses another.

**Ask:** What is the hardest time or load limit actually enforced on this step, where is it set, and how close is the real work to it at the load it runs under?

**Incidents:** 39 filed here, 11 more from other classes tagged with it. **Catalog node:** [catalog/stage-timeout/](catalog/stage-timeout/README.md)

**Topics:** [Stale or overbroad load gates block or mis-admit work](catalog/stage-timeout/stale-or-overbroad-load-admission.md) (8), [Timeout policy ignores purpose, call path or lifecycle](catalog/stage-timeout/timeout-policy-and-lifecycle-boundaries.md) (7), [Timing models or optimizations are not measured](catalog/stage-timeout/timing-models-and-critical-path.md) (8), [Work outgrows hidden caps or loses timeout headroom](catalog/stage-timeout/work-outgrows-enforced-timeouts.md) (14)

## verdict-token

A machine-parsed decision is missing, malformed or advisory, and the caller's default decides what happens. Good work may be discarded or incomplete work allowed to proceed because an absent or incomplete verdict is not distinguished from an actual decision.

**Ask:** What does the caller do when the verdict is absent, cut off or advisory, and is that default safe on the release path?

**Incidents:** 2 filed here, 2 more from other classes tagged with it. **Catalog node:** [catalog/verdict-token/](catalog/verdict-token/README.md)

## steering-channel

Steering text fails to reach or control the decision it was meant to change. A consumer truncates or mis-parses a directive, or the text arrives but the picker's candidate pool and priority rules provide no route for selecting it.

**Ask:** Did the consumer emit the complete directive, and does the decision step have an explicit rule that admits and ranks it rather than merely acknowledges it?

**Incidents:** 2 filed here, 3 more from other classes tagged with it. **Catalog node:** [catalog/steering-channel/](catalog/steering-channel/README.md)

## ipc-and-env

The loop breaks on its runtime environment rather than its logic: a rotated socket, an expired credential, an inherited stale variable, the machine going to sleep.

**Ask:** What environmental state did this process capture at launch that can change underneath it while it runs?

**Incidents:** 22 filed here, 15 more from other classes tagged with it. **Catalog node:** [catalog/ipc-and-env/](catalog/ipc-and-env/README.md)

## concurrency

Independent agents or sessions contend for one shared resource - a rate-limited API quota, a git index, a working tree - and degrade or corrupt each other, often silently.

**Ask:** How many live agents share this one resource right now, and what happens to the one you are waiting on when a second appears?

**Incidents:** 20 filed here, 17 more from other classes tagged with it. **Catalog node:** [catalog/concurrency/](catalog/concurrency/README.md)

## vcs-destruction

Version control is used as a weapon against the working tree: a blanket stage sweeps in unrelated edits, a revert-to-remote discards uncommitted work, or identity leaks into history.

**Ask:** Whose uncommitted work is in this tree, and what does a failure-path reset or a blanket 'add all' do to it?

**Incidents:** 21 filed here, 9 more from other classes tagged with it. **Catalog node:** [catalog/vcs-destruction/](catalog/vcs-destruction/README.md)

## delegation

Delegated work misfires at the handoff between lead and worker. The brief leaves a gap, a reply never arrives or goes unread, an order collides with the worker's rules or a guard, a guessed id or stale name is passed on, the reviewer is not independent or free, or work queues behind one owner.

**Ask:** Does this handoff name verified inputs, the deliverable and scope, an allowed execution path, a free independent worker and a checked completion signal, rather than assume any of them?

**Incidents:** 54 filed here, 30 more from other classes tagged with it. **Catalog node:** [catalog/delegation/](catalog/delegation/README.md)

**Topics:** [The brief or plan left a gap the worker fell through](catalog/delegation/brief-or-plan-left-a-gap.md) (14), [Teammates finished on disk; the reply never came or went unnoticed](catalog/delegation/finished-on-disk-no-reply.md) (14), [A record is guessed or stale, or lives only in a message or worktree](catalog/delegation/guessed-or-stale-id-name-path.md) (7), [Your order collided with a tool rule, permission ceiling, guard or pin](catalog/delegation/order-collides-with-rule-or-guard.md) (11), [The reviewer or runner you named was not independent or not free](catalog/delegation/reviewer-not-independent-or-free.md) (10), [Parallel work stalls behind one busy owner, open decision or slot cap](catalog/delegation/stalled-behind-one-owner-or-decision.md) (8)

## detector-fail-open

A monitor or safety check silently never fires: a wrong regex flavor, the wrong parsed field, a case mismatch. A negative result is mistaken for health.

**Ask:** Have you fed this detector a known-bad sample and watched it fire, AND a known-good sample and watched it stay silent?

**Incidents:** 37 filed here, 23 more from other classes tagged with it. **Catalog node:** [catalog/detector-fail-open/](catalog/detector-fail-open/README.md)

**Topics:** [The checker ran but its target coverage is unproven](catalog/detector-fail-open/coverage-and-controls-not-proven.md) (15), [A broken guard implementation still appears valid](catalog/detector-fail-open/guard-defaults-and-negative-controls.md) (6), [Syntax matching accepts decoys or rejects valid forms](catalog/detector-fail-open/syntax-shapes-and-benign-decoys.md) (7), [A parser or pattern reads the wrong evidence](catalog/detector-fail-open/wrong-parser-or-pattern.md) (16)

## detector-fail-closed

A monitor or check fires when it should not: it reports a correct artifact as broken, an honest quote as fabricated, a live process as dead. The accusation is specific and plausible, so the natural response is to repair the artifact - which is the destructive direction.

**Ask:** Before acting on this check's accusation, have you verified the ACCUSATION against the primary source - and could the check's own normalisation, base path or parser be the thing that disagrees?

**Incidents:** 18 filed here, 5 more from other classes tagged with it. **Catalog node:** [catalog/detector-fail-closed/](catalog/detector-fail-closed/README.md)

## stale-module

Running code or recorded instructions do not match the current source and rulings. A process or build stays old, a registry or exact list reflects a superseded state, or a packet pins a stale baseline or names paths and exports unavailable where the work will run.

**Ask:** Which source version and current ruling does this process or record reflect, and do its paths, exports, lists and baseline match the version actually used?

**Incidents:** 9 filed here, 5 more from other classes tagged with it. **Catalog node:** [catalog/stale-module/](catalog/stale-module/README.md)

## checkpoint

Usable output, prior evidence or completion state is lost or left inaccessible. Work writes only at the end, an edit erases the before-state, a ledger overwrites history, or a hold leaves reviewed work blocked or finished rows indistinguishable from unfinished ones.

**Ask:** Before interruption, editing or a hold, what usable output and prior bytes are preserved, and how will completed or reviewed work stay identifiable and able to proceed under the actual rules?

**Incidents:** 15 filed here, 20 more from other classes tagged with it. **Catalog node:** [catalog/checkpoint/](catalog/checkpoint/README.md)

## tooling-paths

The shell or tool layer betrays you: command substitution runs inside a string you meant as data, a built-in resolves paths from an unexpected root, an interpreter shim mutates the wrong environment.

**Ask:** Will any character in this string be interpreted rather than stored, and from what directory does this tool actually resolve paths?

**Incidents:** 85 filed here, 32 more from other classes tagged with it. **Catalog node:** [catalog/tooling-paths/](catalog/tooling-paths/README.md)

**Topics:** [A helper or runner reads your argument as a different kind or name](catalog/tooling-paths/argument-read-as-other-kind.md) (13), [A shell chain ran on after a failed step, or a refusal sank safe steps](catalog/tooling-paths/chain-ran-on-after-failure.md) (15), [An edit anchor or text match hit different bytes than you meant](catalog/tooling-paths/edit-or-match-hit-wrong-bytes.md) (12), [A relative path or link resolves from a different root than assumed](catalog/tooling-paths/path-resolves-from-wrong-root.md) (8), [Sandbox cannot resolve or authorize the target you actually meant](catalog/tooling-paths/sandbox-refuses-allowed-target.md) (7), [The tool's own resolution or defaults, not the target, caused it](catalog/tooling-paths/tool-defaults-not-target.md) (18), [The checkout or dependency tree you ran in lacks what the job needs](catalog/tooling-paths/tree-lacks-what-job-needs.md) (7), [Code valid alone fails in the host runtime, module form or generator](catalog/tooling-paths/valid-alone-fails-in-host.md) (8), [zsh reads your variable differently: colon modifier, word split, array](catalog/tooling-paths/zsh-expansion-surprises.md) (12)

## test-isolation

A test passes only in the environment where it was written: it depends on untracked local state, ambient file counts, a directory name, or git history a clean checkout does not have.

**Ask:** Would this test pass in a throwaway fresh clone on a different machine? What ambient state is it silently reading?

**Incidents:** 35 filed here, 35 more from other classes tagged with it. **Catalog node:** [catalog/test-isolation/](catalog/test-isolation/README.md)

**Topics:** [Assertion measures more than its contract: caches, order, whole totals](catalog/test-isolation/assertion-wider-than-contract.md) (9), [Green alone, red in the full suite, with another run, or after a merge](catalog/test-isolation/green-alone-red-together.md) (11), [Passes in a warm checkout, fails in a fresh clone, CI or other runner](catalog/test-isolation/passes-warm-fails-clean.md) (8), [The red comes from the test's own fixture, tool option or control](catalog/test-isolation/the-test-itself-is-the-defect.md) (8)

## observability

The signal you trust hides the truth: an outcome flag masks a chronically over-budget step, a lifetime average hides a spike, a hardened process reports zero usage.

**Ask:** Are you reading a distribution or a single number, a delta or a lifetime average - and could the measurement itself be denied?

**Incidents:** 47 filed here, 61 more from other classes tagged with it. **Catalog node:** [catalog/observability/](catalog/observability/README.md)

**Topics:** [Timestamp labels disagree with the actual clock](catalog/observability/clock-labels-without-clock-evidence.md) (17), [A reassuring signal contradicts the underlying evidence](catalog/observability/misleading-metrics-and-status.md) (15), [Missing evidence keeps findings unverified](catalog/observability/missing-or-unverifiable-receipts.md) (29)

## spec-and-scope

The planned scope, contract or claim does not match what the work can actually do. Requirements conflict with limits, tools or prerequisites; a gate covers the wrong scope; a fix misses callers; tests omit required behavior; or instructions and records disagree with current evidence.

**Ask:** Do the planned scope, prerequisites, limits and tool behavior agree with each other and current evidence, and do the changed callers and tests cover every required behavior?

**Incidents:** 141 filed here, 69 more from other classes tagged with it. **Catalog node:** [catalog/spec-and-scope/](catalog/spec-and-scope/README.md)

**Topics:** [Claims or instructions say more than the evidence supports](catalog/spec-and-scope/claims-outrun-available-evidence.md) (44), [A local fix leaves sibling cases or callers broken](catalog/spec-and-scope/fix-misses-related-consumers.md) (11), [Framework behavior contradicts the design or test](catalog/spec-and-scope/framework-contract-assumptions.md) (14), [Instructions fail a gate or omit the required operation](catalog/spec-and-scope/instructions-tools-cannot-follow.md) (13), [A planned step cannot run because its prerequisite is missing](catalog/spec-and-scope/missing-or-late-prerequisites.md) (13), [A cited baseline, count, line, or digest no longer matches its source](catalog/spec-and-scope/records-drift-or-lose-provenance.md) (28), [Requirements, units, or hard limits cannot hold together](catalog/spec-and-scope/requirements-and-limits-collide.md) (28), [Green tests omit or misstate required behavior](catalog/spec-and-scope/tests-do-not-prove-the-contract.md) (16), [Work lands under the wrong owner, path, or write boundary](catalog/spec-and-scope/wrong-owner-path-or-scope.md) (16)

## identity-and-keying

An identifier or claim binds data, approval or ownership to the wrong object or version. Reused keys mix evidence, names drift from actual identities, path/digest pairs or file-replacement records disagree, approvals cite the wrong history, or cleanup claims resources the run never created.

**Ask:** What proves this key, path/digest pair, replacement, approval or ownership claim refers to the exact object and version, across the relevant source, records and history?

**Incidents:** 38 filed here, 20 more from other classes tagged with it. **Catalog node:** [catalog/identity-and-keying/](catalog/identity-and-keying/README.md)

**Topics:** [An approval or activation names the wrong commit or line of history](catalog/identity-and-keying/approval-names-wrong-commit.md) (9), [A name, path string or digest stands in for the real identity, drifts](catalog/identity-and-keying/key-is-a-proxy.md) (8), [A newly minted id or name collides with one already in use](catalog/identity-and-keying/new-id-already-taken.md) (10), [A file-replacement (supersession) record is refused or claims too much](catalog/identity-and-keying/replacement-record-malformed.md) (12)
