import unittest
from unittest.mock import patch
import login

class TestLogin(unittest.TestCase):

    def test_empty_fields(self):
        result = login.validate_login("", "")
        self.assertEqual(result, "empty")

    def test_admin_login(self):
        result = login.validate_login("admin", "1234")
        self.assertEqual(result, "admin")

    @patch("login.database.login_user", return_value=True)
    def test_employee_login_success(self, mock_db):
        result = login.validate_login("john", "password123")
        self.assertEqual(result, "employee")

    @patch("login.database.login_user", return_value=False)
    def test_employee_login_failure(self, mock_db):
        result = login.validate_login("john", "wrongpass")
        self.assertEqual(result, "invalid")

if __name__ == "__main__":
    unittest.main()
