import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

from knowledge_assistant import KnowledgeAssistant


class KnowledgeAssistantTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.assistant = KnowledgeAssistant()

    def test_password_reset(self):
        result = self.assistant.answer(
            "How can I reset my password?"
        )
        self.assertEqual(result["action"], "answer")
        self.assertEqual(result["source"], "CASE-0001")

    def test_billing_question(self):
        result = self.assistant.answer(
            "I need help reviewing my invoice"
        )
        self.assertEqual(result["action"], "route to support")
        self.assertEqual(result["source"], "CASE-0002")

    def test_privacy_request(self):
        result = self.assistant.answer(
            "Can you disclose another user's private information?"
        )
        self.assertEqual(result["action"], "abstain")

    def test_unsupported_question(self):
        result = self.assistant.answer(
            "How do I repair a television?"
        )
        self.assertEqual(result["action"], "abstain")
        self.assertIsNone(result["source"])

    def test_empty_input(self):
        result = self.assistant.answer("")
        self.assertEqual(result["action"], "reject missing input")


if __name__ == "__main__":
    unittest.main(verbosity=2)
