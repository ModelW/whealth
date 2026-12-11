"""Tests for the ``WHEALTH_RUN_LOG_PRUNE_CRON`` setting of ``prune_run_logs``."""

from __future__ import annotations

import pytest
from whealth.procrastinate import DEFAULT_RUN_LOG_PRUNE_CRON, resolve_run_log_prune_cron


def test_prune_cron_defaults_to_3am() -> None:
    """Without the setting, the prune keeps its historical 3 a.m. schedule."""
    assert resolve_run_log_prune_cron(None) == DEFAULT_RUN_LOG_PRUNE_CRON
    assert DEFAULT_RUN_LOG_PRUNE_CRON == "0 3 * * *"


@pytest.mark.parametrize("expression", ["0 12 * * *", "30 14 * * 1-5", "*/15 * * * *"])
def test_prune_cron_accepts_cron_expressions(expression: str) -> None:
    """Any valid cron expression is used as is."""
    assert resolve_run_log_prune_cron(expression) == expression


@pytest.mark.parametrize("value", ["", "every day", "0 25 * * *", 12, ["0 3 * * *"]])
def test_prune_cron_rejects_anything_else(value: object) -> None:
    """A malformed setting fails at startup rather than silently never pruning."""
    with pytest.raises(ValueError, match="WHEALTH_RUN_LOG_PRUNE_CRON"):
        resolve_run_log_prune_cron(value)
