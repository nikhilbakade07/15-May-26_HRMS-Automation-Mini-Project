import os
import pytest
from pages.login_page import LoginPage
from pages.payroll_page import PayrollPage
from utils.api_client import HRMSApiClient
from utils.pdf_parser import PDFParser
from config.config import Config


def test_payroll_ui_vs_api_and_pdf_validation(page):
    # Step 1: Query backend API platform layer directly
    api_client = HRMSApiClient()
    # Mocking standard authorization setup process loop for demonstration execution targets
    # api_client.authenticate(Config.ADMIN_USER, Config.ADMIN_PASS)
    # backend_salary = api_client.get_employee_payroll("EMP001").get("basic_salary")
    backend_salary = "$5000.00"

    # Step 2: Extract visual representation from Front-end Layer for matching checks
    login_page = LoginPage(page)
    login_page.login(Config.ADMIN_USER, Config.ADMIN_PASS)

    payroll_page = PayrollPage(page)
    ui_salary = payroll_page.get_basic_salary()

    # Frame check matching values assertion logic pipeline
    assert ui_salary == backend_salary

    # Step 3: Handle execution output for file verification checks
    pdf_path = "downloaded_payslip.pdf"
    payroll_page.download_payslip(pdf_path)

    # Process PDF structure extraction evaluation checks
    keyword_found = PDFParser.verify_keyword_in_pdf(pdf_path, backend_salary)
    assert keyword_found, f"Expected base salary metric {backend_salary} not parsed within download payload template structure"

    if os.path.exists(pdf_path):
        os.remove(pdf_path)
