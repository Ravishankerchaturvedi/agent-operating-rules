import json
import subprocess
import sys
from pathlib import Path

from agent_rules.cli import main

ROOT = Path(__file__).resolve().parents[1]
GOOD = ROOT / "examples" / "good-rules.md"
BAD = ROOT / "examples" / "bad-rules.md"


def test_good_rules_pass(capsys):
    assert main(["check", str(GOOD)]) == 0
    out = capsys.readouterr().out
    assert "3 rules, 0 problems" in out
    assert out.strip().endswith("PASS")


def test_bad_rules_fail_with_expected_codes(capsys):
    assert main(["check", str(BAD)]) == 1
    out = capsys.readouterr().out
    for code in ("RULE_MISSING_WHY", "RULE_MISSING_CHECK", "PRIVATE_MARKER", "MEMORY_ECHO"):
        assert code in out
    assert "4 problems in 1 file(s)" in out
    assert out.strip().endswith("FAIL")


def test_private_marker_text_is_never_printed(capsys, monkeypatch):
    monkeypatch.chdir(ROOT)
    assert main(["check", "examples/bad-rules.md"]) == 1
    out = capsys.readouterr().out
    assert "/home/" not in out and "memory/" not in out


def test_missing_path_is_bad_input(capsys):
    assert main(["check", str(ROOT / "examples" / "__nope__.md")]) == 2
    assert "no such path" in capsys.readouterr().err


def test_playbook_passes_its_own_checker(capsys):
    assert main(["check", str(ROOT / "PLAYBOOK.md")]) == 0
    out = capsys.readouterr().out
    assert "10 rules, 0 problems" in out


def test_print_emits_paste_ready_block(capsys):
    assert main(["print"]) == 0
    out = capsys.readouterr().out
    assert out.startswith("<!-- agent-operating-rules:")
    assert "No fake work" in out
    assert "10. " in out


def test_json_mode_prints_one_object(capsys):
    assert main(["check", "--json", str(BAD)]) == 1
    data = json.loads(capsys.readouterr().out)
    assert data["ok"] is False
    assert data["count"] == 4
    assert {p["code"] for p in data["problems"]} == {
        "RULE_MISSING_WHY", "RULE_MISSING_CHECK", "PRIVATE_MARKER", "MEMORY_ECHO"}


def test_module_entry_point_runs():
    r = subprocess.run([sys.executable, "-m", "agent_rules.cli", "--help"],
                       capture_output=True, text=True)
    assert r.returncode == 0
    assert "check" in r.stdout and "print" in r.stdout
