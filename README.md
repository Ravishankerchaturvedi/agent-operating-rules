# agent-operating-rules

[![tests](https://github.com/Ravishankerchaturvedi/agent-operating-rules/actions/workflows/tests.yml/badge.svg)](https://github.com/Ravishankerchaturvedi/agent-operating-rules/actions/workflows/tests.yml)
![python](https://img.shields.io/badge/python-3.10%2B-blue)
![license](https://img.shields.io/badge/license-MIT-green)
![dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

**Rules copied out of private memory files publish your private context and freeze yesterday's procedure - write them fresh from the field, and give every rule a check.** This is a playbook of ten operating rules for AI agents doing unattended work, each carrying the field incident that earned it and the check that proves it held, plus `agent-rules`, a standard-library CLI that keeps any shareable rules file in that shape.

## Problem

Rules for AI agents usually start life as private working notes - a memory file, a session log, a standing instruction. Publishing them as-is means publishing the client names and machine paths they accumulated, and freezing the procedure they outgrew. So the rules that do get published tend to be vague ("be careful"), unverifiable, or quietly copied from somewhere private.

And agents working unattended fail in known ways: they trust a stale handover, split one change into three, pad an empty day, rush a missed slot, or quietly substitute a sample file for a source they could not reach - each time with a green report.

This repo is the fix on both ends: ten rules written fresh from one operation's field record, and a checker (`agent-rules check`) that fails any shareable rules file whose rules have no field reason, no check, or that leak private markers and private memory-store references. The full playbook is in [PLAYBOOK.md](PLAYBOOK.md).

## Install

```bash
pip install -e .[test]
```

Python 3.10 or newer; no dependencies beyond `pytest` for the tests.

## Quickstart

Check a well-formed rules file, then a deliberately broken one:

```bash
agent-rules check examples/good-rules.md
agent-rules check examples/bad-rules.md
```

Real output of those commands (run on 2026-11-27):

```
$ agent-rules check examples/good-rules.md
examples/good-rules.md: 3 rules, 0 problems
PASS
$ agent-rules check examples/bad-rules.md
examples/bad-rules.md:9: PRIVATE_MARKER: line 9: absolute Unix home path (match redacted)
examples/bad-rules.md:22: MEMORY_ECHO: line 22: references a private memory store (match redacted); rewrite the rule from the field instead
examples/bad-rules.md: RULE_MISSING_WHY: rule '2. No fake work' has no Why: line - a rule without its field reason is decoration
examples/bad-rules.md: RULE_MISSING_CHECK: rule '2. No fake work' has no Check: line - a rule without a check is a wish
4 problems in 1 file(s)
FAIL
```

The broken fixture is the tool working: one rule skips its field reason and its check, one line cites a private memory store, and one line leaks a machine path - each reported with its file and line, the matched text itself redacted.

## How it works

Every rule is written in the same three-part shape: the rule, the field **Why** (the incident that earned it, names removed), and the **Check** (what proves it held). The shape is the point: a rule without a check is a wish, and a rule without its incident is decoration.

`agent-rules` keeps rules files in that shape:

- `agent-rules check <file-or-folder>` parses a rules file and fails it when a rule has no `Why:` or `Check:` line, when the file has no title or no rules at all, or when the file contains private markers (home paths, private IP addresses, common token shapes) or echoes of private memory stores. The matched text is never printed.
- `agent-rules print` prints the ten one-line rules as a paste-ready block.

The playbook passes its own checker:

```
$ agent-rules check PLAYBOOK.md
PLAYBOOK.md: 10 rules, 0 problems
PASS
```

One worked example - one release built under the rules, with the real artifacts - is in [examples/worked-example.md](examples/worked-example.md).

## Use it with AI agents

Paste the one-line rules into the agent's rules file (real output, run on 2026-11-27):

```
$ agent-rules print
<!-- agent-operating-rules: paste this block into AGENTS.md or your agent rules file -->

1. Prove the state in front of you before you act: re-derive it from the repo and its artifacts, never from a summary.
2. One task, one change: never split one change into several, and never bundle an unrelated edit into it.
3. No fake work: an empty change, a whitespace-only edit, a filler file or a padded list is worse than reporting nothing.
4. Nothing due means nothing done: never manufacture work so the day has something to show.
5. A missed slot moves; it is never rushed: late is recoverable, rushed is not.
6. Stay inside the sandbox: no keys, no pushes, no writes outside the working directory; assume every byte you write may be published.
7. Run small on shared machines: short commands, bounded output, nothing left running behind you.
8. A claim needs an artifact and an artifact needs a date: no file, no fact.
9. When the real thing is not possible, say so and stop: a clean failure beats a creative success.
10. Write rules fresh from the field: memory files are inputs to the lesson, never copy-paste sources.
```

- Exit code `0` = pass, `1` = problems found (each printed as `file: CODE: message`), `2` = bad input (a missing path, or a folder with no markdown files).
- Make `agent-rules check` the last step before a rules file is shared or published: in CI, `agent-rules check docs/agent-rules.md` fails the build on any violation.
- The repo ships a `SKILL.md`, so coding agents that read skills (for example Claude Code) can apply the method to rules they write themselves.

## Limits

- The checker judges format, not wisdom: a rules file can pass with terrible rules in it. Judging the content stays a human step.
- The private-marker patterns are a floor, not a ceiling: they catch home paths, private IP addresses and common token shapes, and no more. Site-specific secrets need a real secret scanner in CI.
- `check` reads plain Markdown headings (`# ` title, `## ` rules); a rules file in another format needs its own checker.
- The ten rules are one operator's field practice; treat them as strong defaults, not standards.

## License

The code is available under the [MIT License](LICENSE). The playbook, README,
examples, and other prose are available under [CC BY 4.0](LICENSE-CC-BY-4.0).

## About

Built by Ravi Shanker Chaturvedi at RAD Media, Mumbai. This is the rulebook our own agent team works by; we build AI systems for growing businesses. Questions, bugs or a custom build: open an issue.
