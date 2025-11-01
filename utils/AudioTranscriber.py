import whisper
import os


def TranscribeAudio(FilePath):
    if not os.path.exists(FilePath) or os.path.getsize(FilePath) == 0:
        raise ValueError(f"Audio file not found or empty: {FilePath}")

    Model = whisper.load_model("base")
    Result = Model.transcribe(FilePath)
    TranscriptList = [
        {"text": segment["text"], "start": segment["start"]}
        for segment in Result["segments"]
    ]
    return TranscriptList
