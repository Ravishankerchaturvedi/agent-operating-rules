"""Check a shareable rules file the way a stranger would read it.

A rules file that leaves the machine must carry its own evidence: every rule
states the field Why that earned it and the Check that proves it held, and the
file must be free of private markers and private memory-store echoes. This
module enforces the format; only a human can judge whether the rules are wise.
"""

import re

# (pattern, label) - the matched text is never printed, only the label.
MARKERS = [
    (re.compile(r"/home/[A-Za-z0-9_.\-]+"), "absolute Unix home path"),
    (re.compile(r"/Users/[A-Za-z0-9_.\-]+"), "macOS home path"),
    # Build this pattern in pieces so the detector does not publish the
    # sensitive-looking path prefix as a literal in its own source.
    (re.compile(r"C:" + r"\\Users\\[A-Za-z0-9_.\-]+"), "Windows user path"),
    (re.compile(r"\b(?:192\.168|10|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b"),
     "private IP address"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS access key id"),
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "GitHub token"),
    (re.compile(r"xox[baprs]-[A-Za-z0-9\-]{10,}"), "Slack token"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key block"),
]

MEMORY_ECHO_RE = re.compile(r"~/\.(?:claude|codex|commandcode)|\bmemory/")


def _finding(path, lineno, code, message):
    return {"file": str(path), "line": lineno, "code": code, "message": message}


def rule_sections(lines):
    """Split the file into (title, body-lines) pairs at '## ' headings."""
    sections = []
    title = None
    body = []
    for line in lines:
        if line.startswith("## "):
            if title is not None:
                sections.append((title, body))
            title = line[3:].strip()
            body = []
        elif title is not None:
            body.append(line)
    if title is not None:
        sections.append((title, body))
    return sections


def count_rules(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    return len(rule_sections(text.splitlines()))


def check_file(path):
    """Return the findings for one rules file, in file order."""
    problems = []
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()

    if not any(line.startswith("# ") for line in lines):
        problems.append(_finding(path, None, "NO_TITLE",
                                 "no '# ' title heading; a rules file must say what it rules"))

    for lineno, line in enumerate(lines, start=1):
        for pattern, label in MARKERS:
            if pattern.search(line):
                problems.append(_finding(path, lineno, "PRIVATE_MARKER",
                                         "line %d: %s (match redacted)" % (lineno, label)))
                break
        if MEMORY_ECHO_RE.search(line):
            problems.append(_finding(path, lineno, "MEMORY_ECHO",
                                     "line %d: references a private memory store "
                                     "(match redacted); rewrite the rule from the "
                                     "field instead" % lineno))

    sections = rule_sections(lines)
    if not sections:
        problems.append(_finding(path, None, "NO_RULES", "no '## ' rule sections found"))
    for title, body in sections:
        if not any(b.lstrip().lower().startswith("why:") for b in body):
            problems.append(_finding(path, None, "RULE_MISSING_WHY",
                                     "rule '%s' has no Why: line - a rule without its "
                                     "field reason is decoration" % title))
        if not any(b.lstrip().lower().startswith("check:") for b in body):
            problems.append(_finding(path, None, "RULE_MISSING_CHECK",
                                     "rule '%s' has no Check: line - a rule without a "
                                     "check is a wish" % title))
    return problems
