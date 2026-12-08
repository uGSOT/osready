"""Tests for JSON report output and the `osready check --json` CLI flag."""

import json
import sys

import pytest

from osready.cli import main
from osready.models import CheckResult
from osready.reports.json_report import print_json_report


def test_print_json_report_outputs_structured_json(capsys):
    """Ensure JSON report prints score, blocking status, and all check fields."""
    results = [
        CheckResult(name="Check A", passed=True, message="OK", severity="high"),
        CheckResult(name="Check B", passed=False, message="Missing", severity="low"),
    ]

    print_json_report(results)
    data = json.loads(capsys.readouterr().out)

    assert data["score"] == 9
    assert data["blocking_failure"] is False
    assert data["results"] == [
        {"name": "Check A", "passed": True, "message": "OK", "severity": "high"},
        {
            "name": "Check B",
            "passed": False,
            "message": "Missing",
            "severity": "low",
        },
    ]


def test_cli_check_json_flag(tmp_path, monkeypatch, capsys):
    """Verify `osready check --json` emits parseable JSON and preserves terminal default."""
    monkeypatch.setattr(sys, "argv", ["osready", "check", str(tmp_path), "--json"])
    with pytest.raises(SystemExit) as exc:
        main()

    assert exc.value.code in (0, 1)
    data = json.loads(capsys.readouterr().out)
    assert isinstance(data["score"], (int, float))
    assert isinstance(data["results"], list)
    assert len(data["results"]) > 0

    monkeypatch.setattr(sys, "argv", ["osready", "check", str(tmp_path)])
    with pytest.raises(SystemExit):
        main()
    assert "OpenSourceReady report" in capsys.readouterr().out
