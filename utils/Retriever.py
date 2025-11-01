from utils.VideoParser import VideoParser
from utils.PdfParser import PdfParser
from utils.Embedder import Embedder
from utils.VectorStore import VectorStore

class Retriever:
    def __init__(self, ModelName="all-MiniLM-L6-v2", EmbeddingDimension=384):
        self.EmbedderInstance = Embedder(ModelName)
        self.VectorStoreInstance = VectorStore(EmbeddingDimension)

    def LoadPdf(self, PdfPath):
        ChunkList = PdfParser.ExtractChunks(PdfPath)
        EnrichedChunks = self.EmbedderInstance.EmbedChunks(ChunkList)
        self.VectorStoreInstance.BuildIndex(EnrichedChunks)

    def LoadVideo(self, VideoUrl):
        ChunkList = VideoParser.ExtractChunksFallback(VideoUrl)
        EnrichedChunks = self.EmbedderInstance.EmbedChunks(ChunkList)
        self.VectorStoreInstance.BuildIndex(EnrichedChunks)

    def Query(self, QueryText, TopK=3):
        QueryEmbedding = self.EmbedderInstance.TransformerModel.encode(QueryText)
        Results = self.VectorStoreInstance.Search(QueryEmbedding, TopK)
        return Results