# The tool's own resolution or defaults, not the target, caused it

[Catalog](../README.md) / [tooling-paths](README.md) / tool-defaults-not-target

**Go here if:** 'command not found' in a log, a syntax check ran the script, a launch with no process or output, a wrapper ran zero tests, a scoped-config error the real build never raises, a fetch called 'blocked'

**Rule:** Pin tools by absolute path and verify each wrapper, launch form and config exists and behaves as assumed in THIS shell before relying on it; close gates only through the canonical entry; read the tool's error stream and name the failure class before attributing a failure to the target.

16 incidents, 19 occurrences. Ordered by occurrences, then severity, then id.

## Incidents

### [INC-0640](../../incidents/INC-0640-a-fact-was-recorded-as-unverified-because-the-web-search-too.md) - A fact was recorded as unverified because the web-search tool errored, while the page-fetch tool and other retrieval routes still worked
- occurrences 3, severity medium, status mitigated
- **Signature:** A research note writes unverified or unchecked beside a fact right after one retrieval tool errored, and no other route is listed as tried.
- **Rule:** Write unverified only after every retrieval route has failed, not one endpoint: when a search tool errors, run the documented fallbacks (news feeds through the page fetcher, a direct fetch of the likely source, reference and filing searches) and list the routes tried beside the gap word.
- **Recurrences:**
  - 2026-11-16 - A triage written ten days earlier marked a company's funding stage unchecked after the search tool errored; the fallback chain already in the research procedure (news feeds, metasearch, forum and filing searches, a job-board API, direct fetches) settled it in about ten calls and moved a score.
  - 2026-11-25 - A research author marked two vendors' pricing unverified because their pricing route returned a single-page-app shell with no text; the homepage and the site's llms.txt carried the prices. Caught by a reviewer, then by the author's re-fetch.

### [INC-0710](../../incidents/INC-0710-a-tool-deadline-returned-control-before-long-commands-had-fi.md) - A tool deadline returned control before long commands had finished
- occurrences 2, severity low, status open
- **Signature:** A tool returns at its time limit before a command has finished; the first output can look complete.
- **Rule:** Set an explicit foreground timeout on a call that may run long, and check that the command has finished before using its output; if the task continues in the background, wait for completion.
- **Recurrences:**
  - 2026-11-29 - A duplicate-check batch in a curation run moved to the background despite a 35-second deadline. The curator waited for the completion notice before using its rankings.

### [INC-0072](../../incidents/INC-0072-four-different-fetch-failures-were-all-reported-as-the-site.md) - Four different fetch failures were all reported as 'the site blocks automated access'
- occurrences 1, severity medium, status mitigated
- **Signature:** A fetch returns a connection error, a redirect error or a 403, and the agent's next sentence says the site 'blocks automated access' without naming which of those it was.
- **Rule:** Never report 'the site blocks automated access' from a fetch-tool error. Name the failure class first: client error, redirect loop (cookies), form token, or a challenge page. Only a challenge page or an explicit policy is a real block, and the answer to it is an official API or another source, not a disguise.

### [INC-0307](../../incidents/INC-0307-a-measurement-wrapper-inherited-the-environment-the-tests-re.md) - A measurement wrapper inherited the environment the tests replace
- occurrences 1, severity medium, status fixed
- **Signature:** A timing wrapper found its tool through variables the tests replace on purpose, so runs failed before measuring anything.
- **Rule:** A wrapper that only adds reporting uses fixed absolute tool paths and reads no variable the tests set or replace; an invalid invocation is kept but is neither a red nor a measurement

### [INC-0342](../../incidents/INC-0342-a-shortcut-launcher-lacked-the-protection-the-canonical-entr.md) - A shortcut launcher lacked the protection the canonical entry supplies implicitly
- occurrences 1, severity medium, status fixed
- **Signature:** A gate was run by starting the test runner directly, and a nested fixture's package manager then pruned the host dependency tree.
- **Rule:** Close a gate only through the canonical entry; a shortcut launcher may lack protections the canonical path supplies implicitly

### [INC-0673](../../incidents/INC-0673-a-bare-interpreter-name-resolved-to-a-package-manager-shim-t.md) - A bare interpreter name resolved to a package-manager shim that built an environment and installed packages during a read-only one-liner
- occurrences 1, severity medium, status mitigated
- **Signature:** A step meant only to read files leaves a new environment directory or installed packages in the working tree, and the bare interpreter name on the path turns out to be a package-manager shim.
- **Rule:** In scratch copies or anyone else's tree, call an interpreter by explicit absolute path, never a bare name a shim may answer, and compare the tree before and after every step called read-only; deleting what it created proves nothing alone: only a comparison against a fresh export shows the tree is restored, and even that does not show the run touched nothing outside it.

### [INC-0060](../../incidents/INC-0060-a-probe-hung-on-a-background-child-that-held-the-pipe-and-th.md) - A probe hung on a background child that held the pipe, and the timeout wrapper it relied on did not exist
- occurrences 1, severity low, status fixed
- **Signature:** A shell one-liner starts a long-lived server with a trailing background marker inside a captured pipeline, and wraps the client in a timeout command.
- **Rule:** Never background a long-lived process inside a captured pipeline, and confirm every wrapper command exists on the target OS before relying on it. Read the error stream before theorising about the hang.

### [INC-0369](../../incidents/INC-0369-a-bare-syntax-check-resolved-to-a-different-runtime-that-ign.md) - A bare syntax check resolved to a different runtime that ignored the flag and executed the script
- occurrences 1, severity low, status fixed
- **Signature:** A syntax-check command executed the script it was meant only to parse.
- **Rule:** Run syntax checks with the pinned binary by absolute path, and make every script that can act externally refuse at its first line without its required environment

### [INC-0422](../../incidents/INC-0422-a-scoped-compiler-config-flagged-an-import-style-that-the-ca.md) - A scoped compiler config flagged an import style that the canonical build never compiles
- occurrences 1, severity low, status fixed
- **Signature:** A scoped compile failed on a file the canonical build does not compile.
- **Rule:** Check a scoped compiler diagnostic against the canonical build before calling it a defect; fix a scoped-config artifact in the retained config, not the repository

### [INC-0469](../../incidents/INC-0469-a-long-acceptance-run-launched-with-a-detached-command-insid.md) - A long acceptance run launched with a detached command inside a subshell from a tool shell never started, and no output file existed minutes later
- occurrences 1, severity low, status fixed
- **Signature:** A launched run left no output and no process.
- **Rule:** Launch a long run as a tracked background task, and check that its first output file exists right after the launch

### [INC-0603](../../incidents/INC-0603-a-measurement-wrapper-called-an-agent-cli-inside-a-locked-sh.md) - A measurement wrapper called an agent CLI inside a locked shell and failed before any child ran, and the one-invocation bound was kept by voiding the attempt
- occurrences 1, severity low, status mitigated
- **Signature:** A bounded run exits before any child process starts.
- **Rule:** When a bounded run fails before any child runs, void it openly as a wrapper defect and report the corrected invocation; do not retry silently.

### [INC-0663](../../incidents/INC-0663-an-untested-command-route-rejected-every-call-in-a-fetch-bat.md) - An untested command route rejected every call in a fetch batch
- occurrences 1, severity low, status mitigated
- **Signature:** Every item in a bulk fetch fails at command dispatch before any source can be retrieved.
- **Rule:** Before batching a new CLI invocation, run one representative request through the exact dispatch path and verify the intended result; do not multiply an untested command route.

### [INC-0712](../../incidents/INC-0712-import-based-validation-left-bytecode-in-a-shared-scratch-fo.md) - Import-based validation left bytecode in a shared scratch folder
- occurrences 1, severity low, status open
- **Signature:** A shared scratch folder contains bytecode from import-based validation, with no single writer identified as its source.
- **Rule:** Disable bytecode generation in an import-based validator before it imports the files it checks; do not depend on every caller setting a flag.

### [INC-0720](../../incidents/INC-0720-a-fetch-returned-compressed-bytes-instead-of-readable-text.md) - A fetch returned compressed bytes instead of readable text
- occurrences 1, severity low, status open
- **Signature:** A fetch returns compressed bytes rather than readable output.
- **Rule:** Request decompression on every fetch.

### [INC-0723](../../incidents/INC-0723-a-duplicate-checker-was-first-run-at-its-default-of-five-res.md) - A duplicate checker was first run at its default of five results where the brief asks for the sixth candidate as well
- occurrences 1, severity low, status open
- **Signature:** A ranked check is run at the tool's default number of results, and the brief asks for more candidates than that default returns.
- **Rule:** Read a tool's help for its result limit before running a ranked check.

### [INC-0731](../../incidents/INC-0731-a-syntax-check-wrote-bytecode-even-with-the-no-bytecode-flag.md) - A syntax check wrote bytecode even with the no-bytecode flag set
- occurrences 1, severity low, status open
- **Signature:** A syntax-only check invokes the interpreter's compile module and creates a bytecode directory despite the no-bytecode flag.
- **Rule:** Check syntax by parsing the source, not by running a bytecode-writing compile module; the no-bytecode flag does not prevent explicit compilation.
