import unittest
from src.database import Database
from src.user_service import UserService

class TestIntegration(unittest.TestCase):
    def setUp(self):
        self.db = Database()
        self.service = UserService(self.db)

    def test_user_registration_and_fetch(self):
        result = self.service.register_user(1, "Alice")
        self.assertTrue(result)
        user = self.service.fetch_user(1)
        self.assertEqual(user, "Alice")

    def test_duplicate_registration(self):
        self.service.register_user(2, "Bob")
        result = self.service.register_user(2, "Bob")
        self.assertFalse(result)

    def test_fetch_non_existent_user(self):
        user = self.service.fetch_user(99)
        self.assertIsNone(user)


if __name__ == "__main__":
    unittest.main()
