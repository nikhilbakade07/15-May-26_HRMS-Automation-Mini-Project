import os
import pytest
from pages.login_page import LoginPage
from pages.employee_page import EmployeePage
from config.config import Config


def test_employee_onboarding_lifecycle(page):
    # Setup dummy upload document asset
    dummy_pdf = "contract_sample.pdf"
    with open(dummy_pdf, "w") as f:
        f.write("%PDF-1.4 Mock Contract Document Data Entry")

    # Step 1: HR Admin Authenticates & Creates Record
    login_page = LoginPage(page)
    login_page.login(Config.ADMIN_USER, Config.ADMIN_PASS)

    emp_page = EmployeePage(page)
    emp_page.navigate_to_add_employee()

    emp_id = emp_page.create_employee("Automation", "Engineer", os.path.abspath(dummy_pdf))
    assert emp_id is not None

    # Refresh data persistence validation check
    page.reload()
    assert emp_page.page.locator(emp_page.first_name).inner_text() == ""

    # Cleanup dummy file
    if os.path.exists(dummy_pdf):
        os.remove(dummy_pdf)
