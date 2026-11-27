# Team agent rules (deliberately broken)

This fixture fails `agent-rules check` on purpose. It shows what the checker
catches when a rules file skips the field reason, skips the check, cites a
private store, or leaks a machine path.

## 1. Keep the working tree clean

Never leave scratch files behind; keep them under /home/yourname/agent-scratch instead.

Why: a dirty tree once made three reviewers review the same change twice.
Check: the tree is clean before you report done.

## 2. No fake work

An empty change, a whitespace-only edit or a filler file is not work.

## 3. Write the rules from the field

Why: copied rules inherit private context and stale procedure.
Check: every published rule cites a field incident, names removed.
Source: my memory/notes folder, updated nightly.
