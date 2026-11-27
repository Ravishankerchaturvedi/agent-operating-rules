"""agent-rules command line: check rules files, print the paste-ready block."""

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .checker import check_file, count_rules
from .rules import HEADER, RULES


def _gather_files(target):
    if target.is_dir():
        return sorted(target.glob("*.md"))
    return [target]


def _cmd_check(args):
    target = Path(args.path)
    if not target.exists():
        print("agent-rules: no such path: %s" % args.path, file=sys.stderr)
        return 2
    files = _gather_files(target)
    if not files:
        print("agent-rules: no markdown files in %s" % args.path, file=sys.stderr)
        return 2

    problems = []
    for f in files:
        problems.extend(check_file(f))

    if args.as_json:
        print(json.dumps({"ok": not problems, "count": len(problems),
                          "files": len(files), "problems": problems}, indent=2))
    elif problems:
        for p in problems:
            loc = "%s:%d" % (p["file"], p["line"]) if p["line"] else str(p["file"])
            print("%s: %s: %s" % (loc, p["code"], p["message"]))
        print("%d problem%s in %d file(s)"
              % (len(problems), "" if len(problems) == 1 else "s", len(files)))
        print("FAIL")
    else:
        for f in files:
            print("%s: %d rules, 0 problems" % (f, count_rules(f)))
        print("PASS")
    return 1 if problems else 0


def _cmd_print(args):
    if args.as_json:
        print(json.dumps({"rules": RULES}, indent=2))
        return 0
    lines = [HEADER, ""]
    lines += ["%d. %s" % (i, r) for i, r in enumerate(RULES, start=1)]
    print("\n".join(lines))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="agent-rules",
        description="Operating rules for AI agents: check a shareable rules file, "
                    "print the paste-ready one-line rules.")
    parser.add_argument("--version", action="version",
                        version="agent-rules " + __version__)
    sub = parser.add_subparsers(dest="command", required=True, metavar="command")

    p_check = sub.add_parser("check", help="check a rules file or a folder of them")
    p_check.add_argument("path", help="a rules file, or a folder of .md rules files")
    p_check.add_argument("--json", action="store_true", dest="as_json",
                         help="print one JSON object")
    p_check.set_defaults(func=_cmd_check)

    p_print = sub.add_parser("print", help="print the paste-ready one-line rules")
    p_print.add_argument("--json", action="store_true", dest="as_json",
                         help="print one JSON object")
    p_print.set_defaults(func=_cmd_print)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
