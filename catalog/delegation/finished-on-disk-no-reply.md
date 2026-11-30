# Teammates finished on disk; the reply never came or went unnoticed

[Catalog](../README.md) / [delegation](README.md) / finished-on-disk-no-reply

**Go here if:** A thread shows finished or paused with no message, a reply arrived while you were busy and was never read, an output file stopped changing, or you are about to end a turn waiting on a message.

**Rule:** Never treat a reply as the only signal of completion. Discriminators: when a teammate shows finished or paused, or its output file stops changing, read the file and the run state at once and grade from disk; check who spoke last per teammate instead of assuming silence means running; read a real clock; never end a turn waiting on a message alone.

11 incidents, 19 occurrences. Ordered by occurrences, then severity, then id.

## Incidents

### [INC-0695](../../incidents/INC-0695-an-author-s-final-message-was-the-unexpanded-text-of-a-comma.md) - An author's final message was the unexpanded text of a command meant to print its report; the send confirmation was taken as delivery and the report file deleted
- occurrences 8, severity medium, status mitigated
- **Signature:** A teammate's final message is a command substitution, not prose; the file it names no longer exists; and the teammate's closing text says the full report was sent.
- **Rule:** Paste the report itself into the final message, verify the recipient-visible payload rather than accepting a send confirmation as proof of its contents, and retain any referenced file until the reader confirms receipt.
- **Recurrences:**
  - 2026-11-29 - A curator's final message arrived as an unexpanded command substitution naming a report file that was never written; its review file was complete. The lead caught it by reading the message's first line and listing the directory.
  - 2026-11-29 - A final report arrived wrapped in literal shell syntax despite a plain-text instruction. The recipient checked its first and last lines and stripped the wrapper; this time the report text itself was complete.
  - 2026-11-29 - A placeholder survived unexpanded in one line of a generated correction brief. Reading the generated brief and the page markup caught it before dispatch, and the generator now asserts that no placeholder remains.
  - 2026-11-29 - A reviewer's final message used a literal shell substitution around a here-document despite a plain-text instruction. The lead saw the wrapper on the first and last lines; the full report was inside, so nothing was lost. The lead now checks both lines of every report for shell syntax.
  - 2026-11-29 - An author's final message arrived as a literal command substitution naming a report file, not as the report. The lead read the report from the file and copied it.
  - 2026-11-29 - An author's final message arrived as an unexpanded command that reads the report file, although the brief asked for typed text. The lead read the file it names and saved a copy on arrival.
  - 2026-11-29 - Three cross-review briefs arrived as literal command substitutions. One teammate asked twice for confirmation; two opened the named file and started. The lead read back the delivered text. Pass brief text as an argument from a script and read back the first delivery in each batch.

### [INC-0128](../../incidents/INC-0128-finished-work-sat-for-hours-because-replies-never-arrived-th.md) - Finished work sat for hours because replies never arrived, the clock was misread and worktrees were not swept
- occurrences 7, severity medium, status fixed
- **Signature:** Several teammates finish, no reply arrives, and the lead waits.
- **Rule:** Sweep the disk and read a real clock before trusting replies.
- **Recurrences:**
  - [INC-0317](../../incidents/INC-0317-finished-teammates-sat-unnoticed-because-their-completion-re.md) - 2026-11-01 - Finished teammates sat unnoticed because their completion replies never arrived
  - [INC-0416](../../incidents/INC-0416-ten-teammate-threads-showed-state-paused-with-complete-outpu.md) - 2026-11-02 - Ten teammate threads showed state paused with complete outputs on disk and no reply message
  - [INC-0451](../../incidents/INC-0451-the-lead-missed-eight-teammate-replies-with-no-compaction-an.md) - 2026-11-02 - The lead missed eight teammate replies with no compaction and saw them only through thread activity
  - [INC-0573](../../incidents/INC-0573-teammate-replies-stopped-reaching-the-lead-for-about-25-minu.md) - 2026-11-04 - Teammate replies stopped reaching the lead for about 25 minutes while their files landed on disk
  - [INC-0630](../../incidents/INC-0630-a-lead-ended-its-turn-waiting-for-a-reviewer-s-completion-me.md) - 2026-11-07 - A lead ended its turn waiting for a reviewer's completion message while the reviewer's finished files were already on disk, and nothing moved for days
  - 2026-11-29 - A teammate finished a review and wrote its final message in its own thread, but nothing reached the lead. The file had been complete and unchanged for about half an hour when the lead checked its modification time, read its end and searched the thread. The delivery cause was not established.

### [INC-0091](../../incidents/INC-0091-teammate-replies-arrived-while-the-lead-was-busy-and-were-mi.md) - Teammate replies arrived while the lead was busy and were missed, leaving finished work idle for about 30 minutes
- occurrences 1, severity medium, status fixed
- **Signature:** A teammate finished and replied, but the lead assumed work was still in flight.
- **Rule:** Verify the last speaker per teammate instead of assuming no news means work is running.

### [INC-0449](../../incidents/INC-0449-the-lead-missed-six-teammate-replies-across-a-context-compac.md) - The lead missed six teammate replies across a context compaction and left the critical-path engineer idle for 35 minutes
- occurrences 1, severity low, status fixed
- **Signature:** Replies sat unread after a compaction.
- **Rule:** Check thread activity right after every context compaction, before any other step

### [INC-0730](../../incidents/INC-0730-a-brief-generator-treated-a-populated-output-file-as-a-compl.md) - A brief generator treated a populated output file as a completed assignment
- occurrences 1, severity low, status mitigated
- **Signature:** A generated cross-review brief says a teammate's assignment is complete because its output file contains text, but the teammate has not reported completion.
- **Rule:** Mark an assignment complete only after its teammate reports completion, and pass that status explicitly to the brief generator; do not infer completion from file content.

### [INC-0733](../../incidents/INC-0733-a-read-back-search-could-not-see-a-brief-queued-for-a-busy-t.md) - A read-back search could not see a brief queued for a busy teammate
- occurrences 1, severity low, status open
- **Signature:** A search right after sending a brief returns no copy of the message while its recipient is busy.
- **Rule:** Confirm delivery of a queued brief from the recipient's reply, not from a search issued immediately after sending.
