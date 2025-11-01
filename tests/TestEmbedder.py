import unittest
from utils.Embedder import Embedder

class TestEmbedder(unittest.TestCase):
    def test_EmbedChunks(self):
        SampleChunks = [
            {"Content": "Quantum mechanics describes nature at small scales.", "Source": "Page 1"},
            {"Content": "The Schrödinger equation governs wave function evolution.", "Source": "Page 2"}
        ]

        MyEmbedder = Embedder()
        EnrichedChunks = MyEmbedder.EmbedChunks(SampleChunks)

        print(f"\n✅ Embedded {len(EnrichedChunks)} chunks")
        for Chunk in EnrichedChunks:
            print(f"- {Chunk['Source']}: {Chunk['Content'][:50]}... → {len(Chunk['Embedding'])} dims")

        self.assertEqual(len(EnrichedChunks), 2)
        self.assertIn("Embedding", EnrichedChunks[0])
        self.assertEqual(len(EnrichedChunks[0]["Embedding"]), 384)

if __name__ == "__main__":
    unittest.main()