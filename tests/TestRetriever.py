import unittest
from utils.Retriever import Retriever
from utils.Generator import GenerateAnswer  # ✅ Added for LLM synthesis

class TestRetriever(unittest.TestCase):
    def test_Query(self):
        MyRetriever = Retriever()
        MyRetriever.LoadPdf("tests/assets/sample.pdf")

        QueryText = "ensemble methods and decision trees"
        Results = MyRetriever.Query(QueryText, TopK=2)

        print(f"\n Top 2 results for query: '{QueryText}'")
        for Result in Results:
            print(f"- {Result['Source']}: {Result['Content'][:60]}... → Score: {Result['Score']:.4f}")

        Answer = GenerateAnswer(QueryText, Results)  # ✅ Generate answer
        print(f"\n🧠 Generated Answer:\n{Answer}")

        self.assertEqual(len(Results), 2)
        self.assertIn("Score", Results[0])
        self.assertLessEqual(Results[0]["Score"], Results[1]["Score"])

    def test_VideoQuery(self):
        MyRetriever = Retriever()
        VideoUrl = "https://www.youtube.com/watch?v=YE7VzlLtp-4"
        MyRetriever.LoadVideo(VideoUrl)

        QueryText = "What did the narrator say about Hoytman?"
        Results = MyRetriever.Query(QueryText, TopK=2)

        print(f"\n Top 2 Video results for query: '{QueryText}'")
        for Result in Results:
            print(f"- {Result['Source']}: {Result['Content'][:60]}... → Score: {Result['Score']:.4f}")

        Answer = GenerateAnswer(QueryText, Results)  # ✅ Generate answer
        print(f"\n🧠 Generated Answer:\n{Answer}")

        self.assertEqual(len(Results), 2)
        self.assertIn("Score", Results[0])
        self.assertLessEqual(Results[0]["Score"], Results[1]["Score"])

if __name__ == "__main__":
    unittest.main()