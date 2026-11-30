# delegation

[Catalog](../README.md) / delegation

Delegated work misfires at the handoff between lead and worker. The brief leaves a gap, a reply never arrives or goes unread, an order collides with the worker's rules or a guard, a guessed id or stale name is passed on, the reviewer is not independent or free, or work queues behind one owner.

**Ask:** Does this handoff name verified inputs, the deliverable and scope, an allowed execution path, a free independent worker and a checked completion signal, rather than assume any of them?

**You are probably here if:** Delegated work stalls or misfires: finished files but no reply, a reviewer stopping at an author check, an order a rule refuses, a brief with a gap.

59 incidents filed here (75 occurrences); 31 more filed elsewhere are also tagged delegation.

## Topics

n = occurrences: incidents filed in the topic plus their repeats.

| Topic | Go here if | n | Link |
|---|---|---|---|
| Teammates finished on disk; the reply never came or went unnoticed | A thread shows finished or paused with no message, a reply arrived while you were busy and was never read, an output file stopped changing, or you are about to end a turn waiting on a message. | 19 | [finished-on-disk-no-reply](finished-on-disk-no-reply.md) |
| The brief or plan left a gap the worker fell through | A worker scaffolded a loop a clause did not name, edited a file the brief never listed, stopped on an undefined term, got another role's template line, or hit a prerequisite the audit missed | 15 | [brief-or-plan-left-a-gap](brief-or-plan-left-a-gap.md) |
| Your order collided with a tool rule, permission ceiling, guard or pin | A teammate refused a ruled helper or cannot run a removal; a gate or command guard refused the target you named; an approval prompt fired despite a chat pre-approval; you broke a rule you wrote | 12 | [order-collides-with-rule-or-guard](order-collides-with-rule-or-guard.md) |
| The reviewer or runner you named was not independent or not free | A reviewer stops at its own author check, runs the same model as the author, was pre-named and is busy when the artifact lands, would apply its own text, or an assignment breaks the independence rule | 11 | [reviewer-not-independent-or-free](reviewer-not-independent-or-free.md) |
| A record is guessed or stale, or lives only in a message or worktree | A wrong commit id in a message, a report naming the previous reviewer, a stale roster, a brief pointing at a tree-local path, text only in a message lost, or untracked worktree files as the only copy. | 8 | [guessed-or-stale-id-name-path](guessed-or-stale-id-name-path.md) |
| Parallel work stalls behind one busy owner, open decision or slot cap | Teammates sit idle while one part of a document, one busy owner, one undecided batch of amendments, a runtime cap or a brief low-load window holds everything. | 8 | [stalled-behind-one-owner-or-decision](stalled-behind-one-owner-or-decision.md) |

## Class-level incidents

Filed in this class but in none of its topics.

### [INC-0017](../../incidents/INC-0017-a-killed-detached-loop-resurrects-with-a-new-ppid.md) - A killed detached loop resurrects with a new PPID
- occurrences 1, severity medium, status fixed
- **Signature:** You kill the loop's pid. Later, `ps` shows a fresh pid with ppid 1, running the same loop script, on a new sleep-backoff cycle.
- **Rule:** To stop a well-behaved detached loop, remove the input it polls (a STOP file it honors), not just its pid - a supervisor or scheduler can re-launch a killed pid. Same argv on a new pid = auto-resurrection; different argv = a fresh authorized launch. Hunt the launcher accordingly, and leave a documented STOP so you and the other session do not fight over the process.

### [INC-0385](../../incidents/INC-0385-two-engineers-answered-the-same-stop-diagnosis-independently.md) - Two engineers answered the same STOP diagnosis independently, and agreeing answers let the lead route at once
- occurrences 1, severity low, status fixed
- **Signature:** A STOP had an unknown cause and a single diagnosis would have been unchecked.
- **Rule:** When a STOP cause is unknown, ask for two independent static answers before routing the fix

## Also tagged delegation

31 incidents filed under another home class also carry this class. Listed by the node where they live:

- [false-green/oracle-or-claim-written-from-memory](../false-green/oracle-or-claim-written-from-memory.md): INC-0042, INC-0651, INC-0657, INC-0694
- [spec-and-scope/missing-or-late-prerequisites](../spec-and-scope/missing-or-late-prerequisites.md): INC-0109, INC-0115, INC-0242, INC-0304
- [spec-and-scope/wrong-owner-path-or-scope](../spec-and-scope/wrong-owner-path-or-scope.md): INC-0074, INC-0076, INC-0197, INC-0251
- [false-green/proxy-artifact-cited-as-evidence](../false-green/proxy-artifact-cited-as-evidence.md): INC-0232, INC-0233
- [spec-and-scope/claims-outrun-available-evidence](../spec-and-scope/claims-outrun-available-evidence.md): INC-0704, INC-0706
- [concurrency](../concurrency/README.md): INC-0557
- [detector-fail-closed](../detector-fail-closed/README.md): INC-0693
- [identity-and-keying/new-id-already-taken](../identity-and-keying/new-id-already-taken.md): INC-0671
- [ipc-and-env](../ipc-and-env/README.md): INC-0365
- [observability/missing-or-unverifiable-receipts](../observability/missing-or-unverifiable-receipts.md): INC-0041
- [spec-and-scope/fix-misses-related-consumers](../spec-and-scope/fix-misses-related-consumers.md): INC-0225
- [spec-and-scope/records-drift-or-lose-provenance](../spec-and-scope/records-drift-or-lose-provenance.md): INC-0732
- [spec-and-scope/requirements-and-limits-collide](../spec-and-scope/requirements-and-limits-collide.md): INC-0655
- [spec-and-scope/tests-do-not-prove-the-contract](../spec-and-scope/tests-do-not-prove-the-contract.md): INC-0184
- [stage-timeout/work-outgrows-enforced-timeouts](../stage-timeout/work-outgrows-enforced-timeouts.md): INC-0143
- [stale-module](../stale-module/README.md): INC-0697
- [tooling-paths/path-resolves-from-wrong-root](../tooling-paths/path-resolves-from-wrong-root.md): INC-0177
- [tooling-paths/tree-lacks-what-job-needs](../tooling-paths/tree-lacks-what-job-needs.md): INC-0319
- [tooling-paths/zsh-expansion-surprises](../tooling-paths/zsh-expansion-surprises.md): INC-0207
- [vcs-destruction](../vcs-destruction/README.md): INC-0103

## Practices touching this class

- [PRA-0001](../CORE.md#practices) - The enforcement ladder: pick the cheapest rung that makes the failure impossible
- [PRA-0005](../CORE.md#practices) - Admission control for an agent team on a shared host
