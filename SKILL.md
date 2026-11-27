---
name: agent-operating-rules
description: The standing operating rules for AI agents doing unattended work on real repos - prove the state, make one real change, never fake or pad work, never rush a missed slot. Use when an agent plans its day, reports what it did, or writes rules for other agents.
---

# agent-operating-rules

## When to use
- An agent is about to work unattended: scheduled builds, daily jobs, release lines.
- A rules file for agents is about to be published or shared outside the machine.
- An agent is writing rules for other agents and the source material is private notes.

## Steps
1. Read PLAYBOOK.md: ten rules, each with the field incident that earned it (Why) and the
   observable check that proves it held (Check).
2. Before publishing or sharing a rules file, run `agent-rules check <file-or-folder>`.
   Exit code 0 is pass; 1 lists the problems (a rule without a Why or a Check, private
   markers, private memory-store echoes); fix the rules, not the checker.
3. To give an agent the whole method in one paste, run `agent-rules print` and put the
   block in the repo's AGENTS.md (or your agent rules file).
4. Write new rules the same way: incident, then principle, then rule, then check. Rewrite
   them fresh for the reader - never paste from memory files, which carry private context
   and stale procedure.

## Rules
- A rule without a Check is a wish; a rule without its Why is decoration.
- Every claim needs an artifact and a date; a claim without an artifact is a rumour.
- When the real thing is not possible, say so and stop.
- PLAYBOOK.md passes its own checker; keep it that way when you edit it.
