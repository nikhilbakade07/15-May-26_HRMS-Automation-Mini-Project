from pages.base_page import BasePage

class LeavePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.leave_menu = "//span[text()='Leave']"
        self.apply_leave_tab = "//a[text()='Apply']"
        self.leave_type_dropdown = ".oxd-select-text"
        self.from_date = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[1]/div/div[2]/div/div/input"
        self.to_date = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[2]/div/div[2]/div/div/input"
        self.apply_btn = "button[type='submit']"
        self.error_message_banner = ".oxd-input-group__message"

    def apply_leave(self, leave_type, start_date, end_date):
        self.click(self.leave_menu)
        self.click(self.apply_leave_tab)
        self.handle_dropdown(self.leave_type_dropdown, leave_type)
        self.handle_datepicker(self.from_date, start_date)
        self.handle_datepicker(self.to_date, end_date)
        self.click(self.apply_btn)

    def get_validation_error(self):
        return self.page.locator(self.error_message_banner).inner_text()
