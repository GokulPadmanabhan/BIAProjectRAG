from sentence_transformers import SentenceTransformer

class Embedder:
    def __init__(self, ModelName="all-MiniLM-L6-v2"):
        self.TransformerModel = SentenceTransformer(ModelName)

    def EmbedChunks(self, ChunkList):
        TextList = [Chunk["Content"] for Chunk in ChunkList]
        EmbeddingList = self.TransformerModel.encode(TextList, show_progress_bar=False)

        EnrichedChunks = []
        for Index in range(len(ChunkList)):
            EnrichedChunk = {
                "Content": ChunkList[Index]["Content"],
                "Source": ChunkList[Index]["Source"],
                "Embedding": EmbeddingList[Index].tolist()
            }
            EnrichedChunks.append(EnrichedChunk)

        return EnrichedChunks