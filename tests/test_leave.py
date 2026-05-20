import pytest
from pages.login_page import LoginPage
from pages.leave_page import LeavePage
from config.config import Config


def test_overlapping_leave_validation(page):
    login_page = LoginPage(page)
    login_page.login(Config.EMP_USER, Config.EMP_PASS)

    leave_page = LeavePage(page)
    # Apply initial range sequence
    leave_page.apply_leave("CAN - Vacation", "2026-06-10", "2026-06-15")

    # Target second attempt overlap sequence validation match
    leave_page.apply_leave("CAN - Vacation", "2026-06-12", "2026-06-14")

    error_text = leave_page.get_validation_error()
    assert "Overlap" in error_text or "Failed" in error_text
