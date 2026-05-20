import pytest
from pages.login_page import LoginPage
from pages.attendance_page import AttendancePage
from config.config import Config

def test_attendance_punch_lifecycle(page):
    login_page = LoginPage(page)
    login_page.login(Config.EMP_USER, Config.EMP_PASS)

    attendance_page = AttendancePage(page)
    # Emulate punching interface options
    attendance_page.click(attendance_page.attendance_menu)
    attendance_page.punch_in("Shift Start - Automated Entry")
    attendance_page.verify_toast_message("Successfully Saved")
