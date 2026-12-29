"""Best-effort operations must handle unexpected errors without leaking details."""

import logging

import json5
import pytest
import yaml

from specify_cli._console import StepTracker
from specify_cli._utils import merge_json_files
from specify_cli.extensions import HookExecutor
from specify_cli.integrations.kimi import _is_speckit_generated_skill


def _fail(*args, **kwargs):
    raise ArithmeticError("private input")


def test_refresh_error_does_not_interrupt_progress(caplog):
    tracker = StepTracker("setup")
    tracker.attach_refresh(_fail)
    with caplog.at_level(logging.DEBUG, logger="specify_cli._console"):
        tracker.complete("setup")
    assert tracker.steps[0]["status"] == "done"
    assert "ArithmeticError" in caplog.text
    assert "private input" not in caplog.text


def test_refresh_still_allows_user_interrupt():
    def interrupt():
        raise KeyboardInterrupt

    tracker = StepTracker("setup")
    tracker.attach_refresh(interrupt)
    with pytest.raises(KeyboardInterrupt):
        tracker.complete("setup")


def test_hook_evaluation_error_denies_execution(tmp_path, monkeypatch, caplog):
    executor = HookExecutor(tmp_path)
    monkeypatch.setattr(executor, "_evaluate_condition", _fail)
    with caplog.at_level(logging.DEBUG, logger="specify_cli.extensions"):
        assert executor.should_execute_hook({"condition": "env.FLAG is set"}) is False
    assert "private input" not in caplog.text


def test_unreadable_skill_metadata_never_proves_ownership(tmp_path, monkeypatch, caplog):
    (tmp_path / "SKILL.md").write_text("---\nmetadata: {}\n---\n", encoding="utf-8")
    monkeypatch.setattr(yaml, "safe_load", _fail)
    with caplog.at_level(logging.DEBUG, logger="specify_cli.integrations.kimi"):
        assert _is_speckit_generated_skill(tmp_path) is False
    assert "private input" not in caplog.text


def test_json_parser_error_preserves_existing_settings(tmp_path, monkeypatch, caplog, capsys):
    path = tmp_path / "settings.json"
    path.write_text('{"existing": true}', encoding="utf-8")
    monkeypatch.setattr(json5, "load", _fail)
    with caplog.at_level(logging.DEBUG, logger="specify_cli._utils"):
        assert merge_json_files(path, {"new": True}, verbose=True) is None
    assert path.read_text(encoding="utf-8") == '{"existing": true}'
    assert "private input" not in caplog.text + capsys.readouterr().out
