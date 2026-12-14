"""Тесты пароля на вход: когда он включается и как ведёт себя при ошибке настройки.

Запуск: python -m pytest tests -q
"""

from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from dashboard.app import GATE_ASK, GATE_BROKEN, GATE_OPEN, gate_state  # noqa: E402

START = "2026-12-18"


def test_before_start_date_dashboard_is_open() -> None:
    assert gate_state(date(2026, 12, 17), START, "secret") == GATE_OPEN


def test_from_start_date_password_is_asked() -> None:
    assert gate_state(date(2026, 12, 18), START, "secret") == GATE_ASK
    assert gate_state(date(2027, 1, 5), START, "secret") == GATE_ASK


def test_start_date_reached_without_password_closes_dashboard() -> None:
    # Забыли задать пароль - дашборд закрыт, а не открыт всем.
    assert gate_state(date(2026, 12, 18), START, "") == GATE_BROKEN


def test_before_start_date_without_password_is_open() -> None:
    assert gate_state(date(2026, 12, 17), START, "") == GATE_OPEN


def test_typo_in_date_closes_dashboard() -> None:
    assert gate_state(date(2026, 12, 1), "18.12.2026", "secret") == GATE_BROKEN


def test_no_date_with_password_asks_immediately() -> None:
    assert gate_state(date(2026, 12, 1), "", "secret") == GATE_ASK


def test_no_settings_at_all_is_open_for_local_run() -> None:
    assert gate_state(date(2026, 12, 1), "", "") == GATE_OPEN
