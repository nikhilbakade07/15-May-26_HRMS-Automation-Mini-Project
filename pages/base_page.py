import os
from playwright.sync_api import Page, expect
from config.config import Config

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.timeout = Config.TIMEOUT

    def navigate(self, path=""):
        self.page.goto(f"{Config.BASE_URL}{path}")

    def click(self, selector: str):
        self.page.wait_for_selector(selector, state="visible", timeout=self.timeout)
        self.page.click(selector)

    def fill(self, selector: str, value: str):
        self.page.wait_for_selector(selector, state="visible", timeout=self.timeout)
        self.page.fill(selector, value)

    def upload_file(self, selector: str, file_path: str):
        self.page.set_input_files(selector, file_path)

    def handle_dropdown(self, dropdown_click_selector: str, option_text: str):
        self.click(dropdown_click_selector)
        option_selector = f"//div[@role='listbox']//*[contains(text(), '{option_text}')]"
        self.click(option_selector)

    def handle_datepicker(self, date_input_selector: str, date_value: str):
        self.fill(date_input_selector, date_value)
        self.page.keyboard.press("Escape")

    def verify_toast_message(self, expected_message: str):
        toast_selector = ".oxd-toast-content"
        self.page.wait_for_selector(toast_selector, state="visible")
        expect(self.page.locator(toast_selector)).to_contain_text(expected_message)
