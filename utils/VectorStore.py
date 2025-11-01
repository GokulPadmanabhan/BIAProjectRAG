import faiss
import numpy as np

class VectorStore:
    def __init__(self, EmbeddingDimension=384):
        self.Index = faiss.IndexFlatL2(EmbeddingDimension)
        self.ChunkList = []

    def BuildIndex(self, EnrichedChunks):
        EmbeddingArray = np.array([Chunk["Embedding"] for Chunk in EnrichedChunks]).astype("float32")
        self.Index.add(EmbeddingArray)
        self.ChunkList = EnrichedChunks

    def Search(self, QueryEmbedding, TopK=3):
        QueryArray = np.array([QueryEmbedding]).astype("float32")
        Distances, Indices = self.Index.search(QueryArray, TopK)

        Results = []
        for Rank in range(len(Indices[0])):
            ChunkIndex = Indices[0][Rank]
            Score = Distances[0][Rank]
            ResultChunk = self.ChunkList[ChunkIndex].copy()
            ResultChunk["Score"] = float(Score)
            Results.append(ResultChunk)

        return Results