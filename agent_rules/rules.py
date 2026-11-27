"""The ten rules as one-line statements.

PLAYBOOK.md is the source of truth: every line here must trace to a numbered
rule section there, with its field Why and its Check. `agent-rules print`
emits this block for pasting into an agent rules file.
"""

HEADER = (
    "<!-- agent-operating-rules: paste this block into AGENTS.md "
    "or your agent rules file -->"
)

RULES = [
    "Prove the state in front of you before you act: re-derive it from the repo and "
    "its artifacts, never from a summary.",

    "One task, one change: never split one change into several, and never bundle an "
    "unrelated edit into it.",

    "No fake work: an empty change, a whitespace-only edit, a filler file or a padded "
    "list is worse than reporting nothing.",

    "Nothing due means nothing done: never manufacture work so the day has something "
    "to show.",

    "A missed slot moves; it is never rushed: late is recoverable, rushed is not.",

    "Stay inside the sandbox: no keys, no pushes, no writes outside the working "
    "directory; assume every byte you write may be published.",

    "Run small on shared machines: short commands, bounded output, nothing left "
    "running behind you.",

    "A claim needs an artifact and an artifact needs a date: no file, no fact.",

    "When the real thing is not possible, say so and stop: a clean failure beats a "
    "creative success.",

    "Write rules fresh from the field: memory files are inputs to the lesson, never "
    "copy-paste sources.",
]
