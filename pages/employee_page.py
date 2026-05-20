from pages.base_page import BasePage


class EmployeePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.pim_menu = "//span[text()='PIM']"
        self.add_emp_btn = "//a[text()='Add Employee']"
        self.first_name = "input[name='firstName']"
        self.last_name = "input[name='lastName']"
        self.emp_id_input = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[1]/div[2]/div[1]/div[2]/div/div/div[2]/input"
        self.save_btn = "button[type='submit']"
        self.file_input = "input[type='file']"

    def navigate_to_add_employee(self):
        self.click(self.pim_menu)
        self.click(self.add_emp_btn)

    def create_employee(self, fname, lname, file_path):
        self.fill(self.first_name, fname)
        self.fill(self.last_name, lname)

        # Capture auto-generated employee ID
        emp_id = self.page.locator(self.emp_id_input).input_value()

        if file_path:
            self.upload_file(self.file_input, file_path)

        self.click(self.save_btn)
        return emp_id
