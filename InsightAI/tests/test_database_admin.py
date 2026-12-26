import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import database as db


class AdminRoleTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database_path = Path(self.temp_dir.name) / "test.db"
        self.db_path_patch = patch.object(db, "DB_PATH", str(self.database_path))
        self.db_path_patch.start()
        db.init_db()
        self.admin_id = db.add_user("admin", "admin@example.com", "hash", "admin")
        self.user_id = db.add_user("member", "member@example.com", "hash")

    def tearDown(self):
        self.db_path_patch.stop()
        self.temp_dir.cleanup()

    def test_promote_and_demote_user_when_another_active_admin_remains(self):
        self.assertTrue(db.set_user_role(self.user_id, "admin"))
        self.assertTrue(db.set_user_role(self.admin_id, "user"))

    def test_cannot_demote_last_active_admin(self):
        self.assertFalse(db.set_user_role(self.admin_id, "user"))
        self.assertEqual(db.get_user_by_id(self.admin_id)["role"], "admin")

    def test_rejects_unknown_role(self):
        with self.assertRaises(ValueError):
            db.set_user_role(self.user_id, "owner")

    def test_missing_user_returns_false(self):
        self.assertFalse(db.set_user_role(999, "admin"))

    def test_admin_stats_count_saved_analyses_by_sentiment(self):
        for sentiment in ("positive", "negative", "neutral"):
            db.save_analysis(
                self.user_id,
                "test",
                f"Sample {sentiment} text",
                sentiment,
                0.9,
                "Technology",
                0.8,
                [],
            )

        stats = db.admin_stats()

        self.assertEqual(stats["users"], 2)
        self.assertEqual(stats["analyses"], 3)
        self.assertEqual(stats["positive"], 1)
        self.assertEqual(stats["negative"], 1)
        self.assertEqual(stats["neutral"], 1)

    def test_admin_history_can_fetch_all_saved_analyses(self):
        db.save_analysis(self.user_id, "test", "Saved sample", "neutral", 0.8, "Technology", 0.7, [])

        rows = db.get_analyses(limit=None)

        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["username"], "member")


if __name__ == "__main__":
    unittest.main()
