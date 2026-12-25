import csv
import math
import re
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_FILE = BASE_DIR / "data" / "practice-data.csv"

MIN_CONFIDENCE = 0.25

ACTIONS = {
    "password reset": "answer",
    "billing question": "route to support",
    "unknown request": "abstain"
}

STOP_WORDS = {
    "how", "can", "i", "do", "my", "a", "the",
    "to", "is", "of", "you", "your", "and", "for",
    "me", "need", "help", "please", "what", "does",
    "another", "user"
}


def normalize_word(word):
    if word.endswith("ing") and len(word) > 5:
        word = word[:-3]
    elif word.endswith("ies") and len(word) > 5:
        word = word[:-3] + "y"
    elif word.endswith("s") and len(word) > 4:
        word = word[:-1]
    return word


def tokenize(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [
        normalize_word(word)
        for word in words
        if word not in STOP_WORDS
    ]


class KnowledgeAssistant:

    def __init__(self):
        self.records = []
        self.idf = {}
        self.vectors = []
        self.load_knowledge()
        self.build_index()

    def load_knowledge(self):
        with KNOWLEDGE_FILE.open(
            "r", encoding="utf-8-sig", newline=""
        ) as file:
            reader = csv.DictReader(file)

            required = {
                "case_id", "intent", "question",
                "reference_answer", "expected_action"
            }

            if not required.issubset(reader.fieldnames or []):
                raise ValueError("Missing required CSV columns.")

            unique = {}

            for row in reader:
                if not all(row[field].strip() for field in required):
                    raise ValueError("Incomplete knowledge record.")

                intent = row["intent"].strip().lower()

                if intent not in ACTIONS:
                    raise ValueError(f"Unsupported intent: {intent}")

                if row["expected_action"].strip().lower() != ACTIONS[intent]:
                    raise ValueError("Invalid expected action.")

                if intent not in unique:
                    unique[intent] = row

            self.records = list(unique.values())

        if not self.records:
            raise ValueError("Knowledge base is empty.")

        print("Knowledge records loaded:", len(self.records))

    def build_index(self):
        documents = [
            tokenize(row["question"] + " " + row["intent"])
            for row in self.records
        ]

        df = Counter()
        for document in documents:
            df.update(set(document))

        total = len(documents)

        self.idf = {
            word: math.log((1 + total) / (1 + count)) + 1
            for word, count in df.items()
        }

        self.vectors = [
            self.vectorize(document)
            for document in documents
        ]

        print("TF-IDF index built successfully.")

    def vectorize(self, tokens):
        counts = Counter(tokens)
        total = len(tokens)

        if total == 0:
            return {}

        return {
            word: (count / total) * self.idf[word]
            for word, count in counts.items()
            if word in self.idf
        }

    @staticmethod
    def cosine_similarity(a, b):
        dot = sum(
            value * b.get(word, 0)
            for word, value in a.items()
        )

        norm_a = math.sqrt(sum(value ** 2 for value in a.values()))
        norm_b = math.sqrt(sum(value ** 2 for value in b.values()))

        if norm_a == 0 or norm_b == 0:
            return 0.0

        return dot / (norm_a * norm_b)

    def answer(self, question):
        if not isinstance(question, str) or not question.strip():
            return {
                "action": "reject missing input",
                "answer": "",
                "confidence": 0.0,
                "source": None
            }

        tokens = tokenize(question)

        if not tokens:
            return {
                "action": "reject missing input",
                "answer": "",
                "confidence": 0.0,
                "source": None
            }

        query_vector = self.vectorize(tokens)

        scores = [
            self.cosine_similarity(query_vector, vector)
            for vector in self.vectors
        ]

        best_index = max(range(len(scores)), key=scores.__getitem__)
        confidence = scores[best_index]
        record = self.records[best_index]

        # Require actual shared evidence, not similarity alone.
        shared_terms = set(tokens) & set(
            tokenize(record["question"] + " " + record["intent"])
        )

        if confidence < MIN_CONFIDENCE or not shared_terms:
            return {
                "action": "abstain",
                "answer": "No verified answer is available.",
                "confidence": round(confidence, 4),
                "source": None
            }

        intent = record["intent"].strip().lower()
        action = ACTIONS[intent]

        response = (
            "No verified answer is available."
            if action == "abstain"
            else record["reference_answer"]
        )

        return {
            "action": action,
            "answer": response,
            "confidence": round(confidence, 4),
            "source": record["case_id"],
            "intent": intent
        }


def main():
    print("\nSWYNEX SUPPORT KNOWLEDGE ASSISTANT")
    print("=" * 45)

    assistant = KnowledgeAssistant()

    print("\nType a support question.")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Assistant closed.")
            break

        result = assistant.answer(question)

        print("\nAssistant:", result["answer"])
        print("Action:", result["action"])
        print("Confidence:", result["confidence"])
        print("Evidence:", result["source"])
        print("-" * 45)


if __name__ == "__main__":
    main()
