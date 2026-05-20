from pages.base_page import BasePage

class PayrollPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.payroll_menu = "//span[text()='Payroll']"
        self.employee_salary_row = ".oxd-table-card"
        self.basic_salary_ui = "//div[@data-field='basic']"
        self.download_pdf_btn = "button[aria-label='Download Payslip']"

    def get_basic_salary(self):
        self.click(self.payroll_menu)
        return self.page.locator(self.basic_salary_ui).first.inner_text()

    def download_payslip(self, save_path):
        self.click(self.payroll_menu)
        with self.page.expect_download() as download_info:
            self.click(self.download_pdf_btn)
        download = download_info.value
        download.save_as(save_path)
