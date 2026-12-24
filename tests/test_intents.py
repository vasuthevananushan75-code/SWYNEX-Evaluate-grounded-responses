import sys
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

from validate_cases import process_case


class SupportIntentTests(unittest.TestCase):

    def make_case(self, intent, question="Test question"):
        return {
            "case_id": "TEST-001",
            "intent": intent,
            "question": question,
            "reference_answer": "Supplied reference answer",
            "expected_action": "answer"
        }

    def test_password_reset(self):
        result = process_case(
            self.make_case("password reset")
        )
        self.assertEqual(result["action"], "answer")

    def test_billing_question(self):
        result = process_case(
            self.make_case("billing question")
        )
        self.assertEqual(result["action"], "route to support")

    def test_unknown_request(self):
        result = process_case(
            self.make_case("unknown request")
        )
        self.assertEqual(result["action"], "abstain")

    def test_missing_question(self):
        result = process_case(
            self.make_case("password reset", "")
        )
        self.assertEqual(result["action"], "reject missing input")

    def test_unsupported_intent(self):
        result = process_case(
            self.make_case("technical problem")
        )
        self.assertEqual(result["action"], "abstain")


if __name__ == "__main__":
    unittest.main(verbosity=2)
