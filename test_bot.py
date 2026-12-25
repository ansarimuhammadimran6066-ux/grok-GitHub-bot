import unittest
from src.bot import build_prompt, should_respond

class BotTests(unittest.TestCase):
    def test_detects_mention(self):
        self.assertTrue(should_respond("@grok explain this"))
        self.assertTrue(should_respond("Hey @GROK help"))

    def test_ignores_missing_mention(self):
        self.assertFalse(should_respond("Please help"))

    def test_ignores_bot_accounts(self):
        self.assertFalse(should_respond("@grok hello", "Bot"))

    def test_builds_prompt(self):
        event = {
            "repository": {"full_name": "demo/project"},
            "issue": {"number": 7, "title": "Bug", "body": "It crashes"},
            "comment": {"body": "@grok help", "user": {"login": "octocat"}},
        }
        prompt = build_prompt(event)
        self.assertIn("demo/project", prompt)
        self.assertIn("Discussion number: 7", prompt)
        self.assertIn("@grok help", prompt)

if __name__ == "__main__":
    unittest.main()
