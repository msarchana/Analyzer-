import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

import database as db
import auth
from auth import hash_password, verify_password, valid_email

class AuthTests(unittest.TestCase):
    def test_password_hash_and_verify(self):
        encoded = hash_password("A-long-password-123!")
        self.assertNotEqual(encoded, "A-long-password-123!")
        self.assertTrue(verify_password("A-long-password-123!", encoded))
        self.assertFalse(verify_password("wrong-password", encoded))

    def test_email_validation(self):
        self.assertTrue(valid_email("student@example.com"))
        self.assertFalse(valid_email("not-an-email"))

    def test_registration_creates_user_and_admin_login_requires_admin_role(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            with patch.object(db, "DB_PATH", str(Path(temp_dir) / "auth-test.db")):
                db.init_db()
                ok, message = auth.register("ordinary", "ordinary@example.com", "long-password-123")
                self.assertTrue(ok, message)
                registered = db.get_user_by_login("ordinary")
                self.assertEqual(registered["role"], "user")

                admin_user, message = auth.admin_login("ordinary", "long-password-123")

                self.assertIsNone(admin_user)
                self.assertEqual(message, "This account does not have administrator access.")

    def test_admin_login_accepts_active_admin(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            with patch.object(db, "DB_PATH", str(Path(temp_dir) / "auth-admin-test.db")):
                db.init_db()
                db.add_user("administrator", "admin@example.com", hash_password("long-password-123"), "admin")

                admin_user, message = auth.admin_login("administrator", "long-password-123")

                self.assertEqual(message, "")
                self.assertEqual(admin_user["role"], "admin")

if __name__ == "__main__":
    unittest.main()
