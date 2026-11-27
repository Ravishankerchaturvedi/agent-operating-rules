# Worked example: one release built under the rules

A playbook is only as good as a worked example, so this one is the build of
this very repo, on 2026-11-27. The task: write the operating-rules playbook to
the release bar - real content, real run, no filler - in one working session
on a small shared machine. Here is what each rule did to the work.

## Prove the state before you act (rule 1)

Before writing a line, the session read the gates the release must pass, in
the source, not in a summary: what the release lint requires of a README, how
the truth check parses a Quickstart and its exit-code claims, and what the
private-marker scan looks for. That read changed the design: the checker's
exit codes (pass, problems, bad input) were chosen to be observable and
documented, because the truth check runs the README's own quickstart and
compares the codes it claimed with the codes it observes.

## One task, one change (rule 2)

The session touched exactly one repo: this one. Two small improvements in
neighbouring repos were tempting on the way past; both were written down as
separate candidates instead. The diff a reviewer sees answers one order.

## No fake work, and nothing due means nothing done (rules 3 and 4)

The playbook could have been padded to look bigger: a checklist per rule, a
config file nobody needs, a second checker mode nobody asked for. Instead the
content is ten rules with their incidents, one worked example (this file), two
fixture rules files the checker is run against, and the small CLI that enforces
the format. Nothing in the tree exists to fill space.

## The artifact and the date (rule 8)

Every claim the README makes about this tool is pasted from a real run on
2026-11-27, from the same commands the Quickstart shows. The failing run below
is the tool catching the deliberately broken fixture:

```
$ agent-rules check examples/bad-rules.md
examples/bad-rules.md:9: PRIVATE_MARKER: line 9: absolute Unix home path (match redacted)
examples/bad-rules.md:22: MEMORY_ECHO: line 22: references a private memory store (match redacted); rewrite the rule from the field instead
examples/bad-rules.md: RULE_MISSING_WHY: rule '2. No fake work' has no Why: line - a rule without its field reason is decoration
examples/bad-rules.md: RULE_MISSING_CHECK: rule '2. No fake work' has no Check: line - a rule without a check is a wish
4 problems in 1 file(s)
FAIL
```

The test suite was run the same way, in a fresh environment, before anything
was written up: 8 passed.

## Sandbox and smallness (rules 6 and 7)

The build stayed inside one working directory, touched no keys and no remote
services, and ran its checks in one throwaway environment that was removed
afterwards. The private-marker grep ran over the finished tree before it was
handed on - which is also the check rule 6 asks for.

## Rules written fresh (rule 10)

The ten rules in PLAYBOOK.md were written for this playbook, from incidents,
in this order: incident, principle, rule, check. No rule was pasted out of the
operation's private working notes. The checker enforces the shape a shareable
rules file must keep - which is what makes the next rewrite easier than the
first one was.

## What a stop would have looked like (rule 9)

Had the format checker turned out to be unable to express one of the rules
(the private-marker scan was the risky one), the honest move was to say so and
let the release move to the next slot - not to weaken the rule so the tool
could pass it. That decision never had to be made today, but the rule was
written for the day it does.
