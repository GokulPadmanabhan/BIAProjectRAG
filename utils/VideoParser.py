from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound, VideoUnavailable
from utils.AudioDownloader import DownloadAudioFromYouTube
from utils.AudioTranscriber import TranscribeAudio
from utils.Chunker import ChunkTranscript
from xml.etree.ElementTree import ParseError

class VideoParser:
    @staticmethod
    def ExtractChunksFromTranscript(VideoUrl):
        VideoId = VideoUrl.split("v=")[-1]
        TranscriptList = YouTubeTranscriptApi.get_transcript(VideoId)
        return ChunkTranscript(TranscriptList)

    @staticmethod
    def ExtractChunksFromAudio(VideoUrl):
        AudioPath = DownloadAudioFromYouTube(VideoUrl)
        TranscriptList = TranscribeAudio(AudioPath)
        return ChunkTranscript(TranscriptList)

    @staticmethod
    def ExtractChunksFallback(VideoUrl):
       try:
        return VideoParser.ExtractChunksFromTranscript(VideoUrl)
       except (TranscriptsDisabled, NoTranscriptFound, VideoUnavailable, ParseError):
        return VideoParser.ExtractChunksFromAudio(VideoUrl)
