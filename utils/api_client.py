import requests
from config.config import Config

class HRMSApiClient:
    def __init__(self):
        self.base_url = Config.API_URL
        self.session = requests.Session()

    def authenticate(self, username, password):
        # Simulated authentication for fetching operational backend tokens
        payload = {"username": username, "password": password}
        response = self.session.post(f"{self.base_url}/auth/login", json=payload)
        if response.status_code == 200:
            token = response.json().get("token")
            self.session.headers.update({"Authorization": f"Bearer {token}"})

    def get_employee_payroll(self, emp_id):
        response = self.session.get(f"{self.base_url}/payroll/employees/{emp_id}")
        return response.json() if response.status_code == 200 else {}

    def generate_attendance_record(self, payload):
        response = self.session.post(f"{self.base_url}/attendance/punch", json=payload)
        return response.status_code == 200
