import unittest
import os
from utils.VideoParser import VideoParser
from utils.AudioDownloader import DownloadAudioFromYouTube
from utils.AudioTranscriber import TranscribeAudio

class TestAudioPipeline(unittest.TestCase):
    def test_FullAudioPipeline(self):
        Url = "https://www.youtube.com/watch?v=YE7VzlLtp-4"
        VideoId = "YE7VzlLtp-4"
        AudioPath = os.path.join("downloads", f"{VideoId}.m4a")


        # Step 1: Download audio
        DownloadAudioFromYouTube(Url)
        self.assertTrue(os.path.exists(AudioPath), "Audio file not downloaded")

        # Step 2: Transcribe audio
        ChunkList = TranscribeAudio(AudioPath)
        self.assertGreater(len(ChunkList), 0, "No chunks extracted from audio")

        # Step 3: Print sample chunks
        print(f"\n🎧 Extracted {len(ChunkList)} chunks from audio")
        for Chunk in ChunkList[:3]:
            print(f"- {Chunk['Source']}: {Chunk['Content'][:60]}...")

if __name__ == "__main__":
    unittest.main()