# stale-module

[Catalog](../README.md) / stale-module

Running code or recorded instructions do not match the current source and rulings. A process or build stays old, a registry or exact list reflects a superseded state, or a packet pins a stale baseline or names paths and exports unavailable where the work will run.

**Ask:** Which source version and current ruling does this process or record reflect, and do its paths, exports, lists and baseline match the version actually used?

**You are probably here if:** Merged changes do not take effect, or a packet, registry or exact list disagrees with the current baseline, available paths or exports.

9 incidents filed here (9 occurrences); 5 more filed elsewhere are also tagged stale-module.

## Incidents

This class has no topics, so this node is the leaf. Ordered by occurrences, then severity, then id.

### [INC-0390](../../incidents/INC-0390-a-dispatch-packet-written-for-a-future-branch-went-stale-whe.md) - A dispatch packet written for a future branch went stale when a later ruling started the work elsewhere
- occurrences 3, severity low, status fixed
- **Signature:** A packet named a branch and checkout that a later ruling had superseded.
- **Rule:** Reconcile a dispatch packet with the newest ruling when it lands
- **Recurrences:**
  - [INC-0401](../../incidents/INC-0401-a-dispatch-packet-called-a-root-absent-an-hour-after-it-had.md) - 2026-11-02 - A dispatch packet called a root absent an hour after it had landed
  - [INC-0598](../../incidents/INC-0598-a-go-decision-was-tied-to-a-stale-commit-that-later-rulings.md) - 2026-11-04 - A go decision was tied to a stale commit that later rulings had overtaken, and the ruling moved it to a named condition

### [INC-0021](../../incidents/INC-0021-stale-module-import-shipped-is-not-live.md) - Stale module import: 'shipped' is not 'live'
- occurrences 1, severity high, status mitigated
- **Signature:** A long-running dispatcher's uptime is measured in days. `git log --since=<start>` on the module it imported shows dozens of commits since. The behavior on disk does not match what the process seems to be running.
- **Rule:** A long-running process runs the code it imported AT LAUNCH. Merged is not shipped is not live: git can say 'landed' while the process is still on the old bytecode. Ship a live-lag check that compares process start-time against `git log --since` on the imported module. Role/prompt files read per-run ARE live even when the module is frozen - distinguish them. New config semantics need a restart too.

### [INC-0123](../../incidents/INC-0123-after-activation-a-registry-line-named-a-pending-path-that-n.md) - After activation a registry line named a pending path that no longer existed, and a verifier flagged it
- occurrences 1, severity medium, status fixed
- **Signature:** A verifier reports a missing path that was legitimately moved at activation.
- **Rule:** A verifier must follow moves through history, not require the old path to exist.

### [INC-0697](../../incidents/INC-0697-a-thread-marked-dead-resumed-six-days-later-and-put-a-new-ro.md) - A thread marked dead resumed six days later and put a new round above an approved, append-only review's existing rounds
- occurrences 1, severity medium, status open
- **Signature:** A completion message arrives from a thread recorded as dead, and the working-tree status shows a committed file modified.
- **Rule:** Track a never-run write brief as pending; close the thread or cancel the brief before a target's status changes, and if it has already edited the target, restore the protected bytes from version control and append the new material with a script that proves both parts are unchanged.

### [INC-0405](../../incidents/INC-0405-the-demo-server-served-a-build-made-before-the-merge-so-a-wa.md) - The demo server served a build made before the merge, so a walk after a source merge would have observed nothing new
- occurrences 1, severity low, status fixed
- **Signature:** A walk after a merge would have run against a server built before it.
- **Rule:** A milestone walk needs a fresh build of the merged SHA on its own port, never the running demo server

### [INC-0414](../../incidents/INC-0414-a-static-package-constant-check-before-dispatch-found-a-desi.md) - A static package-constant check before dispatch found a design constant absent on main
- occurrences 1, severity low, status fixed
- **Signature:** A design named a constant that the code on main did not export.
- **Rule:** Before dispatch, check statically that every constant and export the design names exists on main

### [INC-0577](../../incidents/INC-0577-an-exact-list-in-a-test-was-authored-on-an-older-base-and-re.md) - An exact list in a test was authored on an older base and reviewed on a newer one where a new collection already existed
- occurrences 1, severity low, status mitigated
- **Signature:** An exact list of business items is authored before a merge that adds an item, and reviewed after.
- **Rule:** A review of an exact list compares it with the current main product source, including business items, not the internal entries alone.

## Also tagged stale-module

5 incidents filed under another home class also carry this class. Listed by the node where they live:

- [tooling-paths/tree-lacks-what-job-needs](../tooling-paths/tree-lacks-what-job-needs.md): INC-0264, INC-0301
- [false-green/verified-a-different-target](../false-green/verified-a-different-target.md): INC-0145
- [ipc-and-env](../ipc-and-env/README.md): INC-0064
- [spec-and-scope/records-drift-or-lose-provenance](../spec-and-scope/records-drift-or-lose-provenance.md): INC-0296

## Practices touching this class

- [PRA-0002](../CORE.md#practices) - Classify a control by its enforcement point, never by its medium
