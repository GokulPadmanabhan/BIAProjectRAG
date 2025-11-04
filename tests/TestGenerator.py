import unittest
from utils.Generator import GenerateAnswer

class TestGenerator(unittest.TestCase):
    def test_GenerateAnswer(self):
        Query = "What is ensemble learning?"
        TopChunks = [
            {"Content": "Ensemble learning combines multiple models to improve accuracy."},
            {"Content": "Popular ensemble methods include bagging, boosting, and stacking."}
        ]

        Answer = GenerateAnswer(Query, TopChunks)
        print(f"\nGenerated Answer:\n{Answer}")

        self.assertIsInstance(Answer, str)
        self.assertGreater(len(Answer), 20)

if __name__ == "__main__":
    unittest.main()