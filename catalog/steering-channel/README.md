# steering-channel

[Catalog](../README.md) / steering-channel

Steering text fails to reach or control the decision it was meant to change. A consumer truncates or mis-parses a directive, or the text arrives but the picker's candidate pool and priority rules provide no route for selecting it.

**Ask:** Did the consumer emit the complete directive, and does the decision step have an explicit rule that admits and ranks it rather than merely acknowledges it?

**You are probably here if:** A directive or pinned note sits where the loop reads, yet the next iteration ignores it: the consumer's parser never emitted it, or no decision rule ranked it.

2 incidents filed here (2 occurrences); 3 more filed elsewhere are also tagged steering-channel.

## Incidents

This class has no topics, so this node is the leaf. Ordered by occurrences, then severity, then id.

### [INC-0020](../../incidents/INC-0020-a-steering-channel-counts-only-when-the-consumer-s-own-parse.md) - A steering channel counts only when the consumer's own parser emits it
- occurrences 1, severity medium, status fixed
- **Signature:** You wrote the steering text into the right file with the right words. The next iteration's behavior shows no evidence the agent read it.
- **Rule:** A steering channel counts as delivered only when the CONSUMER's own parser emits it - verify by calling that parser, not by inspecting the file. Know its rules: item budget, character budget, format markers. Read the limit in the version ACTUALLY RUNNING, not the newest source. Bound anything injected into every prompt by CHARACTERS, cap at write time, and check what survives.

### [INC-0067](../../incidents/INC-0067-an-operator-directive-was-visible-to-the-planner-but-no-rule.md) - An operator directive was visible to the planner but no rule ranked it, so it was deferred while the loop shipped its own picks
- occurrences 1, severity medium, status fixed
- **Signature:** A directive is placed in the file every role reads first, and the planning role's output acknowledges it and then does something else.
- **Rule:** A directive to an agent system needs a route into the decision, not only visibility. Before queuing one, read the picker's prompt and confirm which rule will select it; if none does, write that rule first.

## Also tagged steering-channel

3 incidents filed under another home class also carry this class. Listed by the node where they live:

- [delegation/finished-on-disk-no-reply](../delegation/finished-on-disk-no-reply.md): INC-0449, INC-0451
- [stage-timeout/work-outgrows-enforced-timeouts](../stage-timeout/work-outgrows-enforced-timeouts.md): INC-0004

## Practices touching this class

- [PRA-0002](../CORE.md#practices) - Classify a control by its enforcement point, never by its medium
