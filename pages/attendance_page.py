from pages.base_page import BasePage

class AttendancePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.attendance_menu = "//span[text()='Attendance']"
        self.punch_in_out_btn = "button[type='submit']"
        self.note_textarea = "textarea[placeholder='Type here']"

    def punch_in(self, note="Punching In"):
        self.fill(self.note_textarea, note)
        self.click(self.punch_in_out_btn)

    def punch_out(self, note="Punching Out"):
        self.fill(self.note_textarea, note)
        self.click(self.punch_in_out_btn)
