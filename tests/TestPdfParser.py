import unittest
from utils.PdfParser import PdfParser

class TestPdfParser(unittest.TestCase):
    def test_ExtractChunks(self):

        ChunkList = PdfParser.ExtractChunks("tests/assets/sample.pdf")

        print(f"\n Extracted {len(ChunkList)} chunks from sample.pdf")
        print("First 3 chunks:")
        for Chunk in ChunkList[:3]:
            print(f"- {Chunk['Source']}: {Chunk['Content'][:80]}...")

        self.assertIsInstance(ChunkList, list)
        self.assertGreater(len(ChunkList), 0)
        self.assertIn("Content", ChunkList[0])
        self.assertIn("Source", ChunkList[0])

if __name__ == "__main__":
    unittest.main()