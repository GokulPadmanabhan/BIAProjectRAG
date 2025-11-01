import unittest
from utils.VectorStore import VectorStore
from utils.Embedder import Embedder

class TestVectorStore(unittest.TestCase):
    def test_Search(self):
        SampleChunks = [
            {"Content": "Quantum mechanics describes nature at small scales.", "Source": "Page 1"},
            {"Content": "The Schrödinger equation governs wave function evolution.", "Source": "Page 2"},
            {"Content": "Einstein's theory of relativity revolutionized physics.", "Source": "Page 3"}
        ]

        MyEmbedder = Embedder()
        EnrichedChunks = MyEmbedder.EmbedChunks(SampleChunks)

        MyVectorStore = VectorStore()
        MyVectorStore.BuildIndex(EnrichedChunks)

        QueryText = "wave function and quantum theory"
        QueryEmbedding = MyEmbedder.TransformerModel.encode(QueryText)
        Results = MyVectorStore.Search(QueryEmbedding, TopK=2)

        print(f"\n🔍 Top 2 results for query: '{QueryText}'")
        for Result in Results:
            print(f"- {Result['Source']}: {Result['Content'][:60]}... → Score: {Result['Score']:.4f}")

        self.assertEqual(len(Results), 2)
        self.assertIn("Score", Results[0])
        self.assertLessEqual(Results[0]["Score"], Results[1]["Score"])

if __name__ == "__main__":
    unittest.main()