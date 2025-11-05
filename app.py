import streamlit as st
from utils.AudioDownloader import DownloadAudioFromYouTube
from utils.AudioTranscriber import TranscribeAudio
from utils.Chunker import ChunkTranscript
from utils.PdfParser import PdfParser
from utils.Embedder import Embedder
from utils.VectorStore import VectorStore
from utils.Generator import GenerateAnswer

st.set_page_config(page_title="RAG Explainer", layout="wide")
st.title("🎙️ RAG Explainer Demo")

# Sidebar: Source selection
SourceType = st.sidebar.radio("Select Source Type", ["YouTube Video", "PDF Document"])
TopK = st.sidebar.slider("Top Chunks to Retrieve", min_value=1, max_value=10, value=3)

# Main input
QueryText = st.text_input("Enter your question")

if SourceType == "YouTube Video":
    VideoUrl = st.text_input("Paste YouTube URL")
    if st.button("Generate Answer") and VideoUrl and QueryText:
        with st.spinner("🔊 Downloading and transcribing audio..."):
            AudioPath = DownloadAudioFromYouTube(VideoUrl)
            TranscriptList = TranscribeAudio(AudioPath)
            Chunks = ChunkTranscript(TranscriptList)

        with st.spinner("🔍 Embedding and indexing chunks..."):
            EmbedderInstance = Embedder()
            EnrichedChunks = EmbedderInstance.EmbedChunks(Chunks)
            VectorStoreInstance = VectorStore()
            VectorStoreInstance.BuildIndex(EnrichedChunks)

        with st.spinner("🧠 Retrieving relevant chunks..."):
            QueryEmbedding = EmbedderInstance.TransformerModel.encode(QueryText)
            TopChunks = VectorStoreInstance.Search(QueryEmbedding, TopK)

        with st.spinner("✍️ Generating answer..."):
            Answer = GenerateAnswer(QueryText, TopChunks)

        st.markdown("## ✅ Answer")
        st.markdown(Answer)

        st.markdown("## 📚 Retrieved Chunks")
        for chunk in TopChunks:
            st.markdown(f"- **{chunk['Source']}**: {chunk['Content'][:200]}... _(Score: {chunk['Score']:.2f})_")

elif SourceType == "PDF Document":
    PdfFile = st.file_uploader("Upload PDF", type=["pdf"])
    if st.button("Generate Answer") and PdfFile and QueryText:
        with st.spinner("📄 Parsing PDF..."):
            with open("temp.pdf", "wb") as f:
                f.write(PdfFile.read())
            Chunks = PdfParser.ExtractChunks("temp.pdf")

        with st.spinner("🔍 Embedding and indexing chunks..."):
            EmbedderInstance = Embedder()
            EnrichedChunks = EmbedderInstance.EmbedChunks(Chunks)
            VectorStoreInstance = VectorStore()
            VectorStoreInstance.BuildIndex(EnrichedChunks)

        with st.spinner("🧠 Retrieving relevant chunks..."):
            QueryEmbedding = EmbedderInstance.TransformerModel.encode(QueryText)
            TopChunks = VectorStoreInstance.Search(QueryEmbedding, TopK)

        with st.spinner("✍️ Generating answer..."):
            Answer = GenerateAnswer(QueryText, TopChunks)

        st.markdown("## ✅ Answer")
        st.markdown(Answer)

        st.markdown("## 📚 Retrieved Chunks")
        for chunk in TopChunks:
            st.markdown(f"- **{chunk['Source']}**: {chunk['Content'][:200]}... _(Score: {chunk['Score']:.2f})_")