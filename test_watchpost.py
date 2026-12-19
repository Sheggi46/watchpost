import sqlite3
import unittest
from unittest.mock import Mock

from watchpost import Watchlist


class BotTests(unittest.TestCase):
    def setUp(self):
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        self.lookup = Mock(return_value=(1, "v1", "url"))
        self.bot = Watchlist(db, self.lookup)
        self.bot.command("/watch Team/App")

    def test_change_only(self):
        sent = []
        self.bot.check(sent.append)
        self.lookup.return_value = (2, "v2", "link")
        self.bot.check(sent.append)
        self.bot.check(sent.append)
        self.assertEqual(sent, ["team/app · v2\nlink"])

    def test_retry_failed_delivery(self):
        self.lookup.return_value = (2, "v2", "link")
        self.bot.check(Mock(side_effect=OSError))
        self.assertEqual(self.bot.rows(), [("team/app", 1)])

    def test_invalid_repo(self):
        self.bot.command("/watch team/..")
        self.assertEqual(self.lookup.call_count, 1)

    def test_remove(self):
        self.bot.command("/watch team/app")
        self.assertEqual(self.bot.command("/list"), "team/app")
        self.bot.command("/remove team/app")
        self.assertFalse(self.bot.rows())
