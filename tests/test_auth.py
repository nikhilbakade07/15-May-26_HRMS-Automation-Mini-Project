import pytest
from pages.login_page import LoginPage
from config.config import Config

def test_login_success(page):
    login_page = LoginPage(page)
    login_page.login(Config.ADMIN_USER, Config.ADMIN_PASS)
    assert "dashboard" in page.url.lower()

def test_login_invalid_credentials(page):
    login_page = LoginPage(page)
    login_page.login("BadUser", "WrongPass123")
    assert login_page.get_error_message() == "Invalid credentials"
