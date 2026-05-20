import pytest
from pages.login_page import LoginPage
from config.config import Config


def test_employee_role_access_restrictions(page):
    login_page = LoginPage(page)
    # Log in as a low-privilege standard employee profile account configuration
    login_page.login(Config.EMP_USER, Config.EMP_PASS)

    # Explicitly attempt straight structural routing injection to break past standard visibility barriers
    page.goto(f"{Config.BASE_URL}/admin/viewAdminModule")

    # Verify app security intercepts access and redirects to safe view (dashboard) or displays access denied banner
    assert "admin/viewAdminModule" not in page.url
