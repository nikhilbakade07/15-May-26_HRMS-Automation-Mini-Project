from pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.username_input = "input[name='username']"
        self.password_input = "input[name='password']"
        self.login_btn = "button[type='submit']"
        self.error_msg = ".oxd-alert-content-text"

    def login(self, username, password):
        self.navigate()
        self.fill(self.username_input, username)
        self.fill(self.password_input, password)
        self.click(self.login_btn)

    def get_error_message(self):
        self.page.wait_for_selector(self.error_msg, state="visible")
        return self.page.locator(self.error_msg).inner_text()
