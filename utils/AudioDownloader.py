import os
import subprocess
import glob

def DownloadAudioFromYouTube(Url, OutputDir="downloads"):
    os.makedirs(OutputDir, exist_ok=True)

    # Extract video ID for predictable filename
    VideoId = Url.split("v=")[-1].split("&")[0]

    # Set output pattern
    OutputPattern = os.path.join(OutputDir, f"{VideoId}.%(ext)s")

    Command = [
        "yt-dlp",
        "-f", "bestaudio",
        "-o", OutputPattern,
        Url
    ]

    try:
        subprocess.run(Command, check=True)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Audio download failed: {e}")

    # Find the downloaded file
    Matches = glob.glob(os.path.join(OutputDir, f"{VideoId}.*"))
    if not Matches:
        raise FileNotFoundError(f"No audio file found for video ID: {VideoId}")

    AudioPath = Matches[0]
    if os.path.getsize(AudioPath) == 0:
        raise ValueError(f"Downloaded audio file is empty: {AudioPath}")

    print(f"✅ Downloaded audio to: {AudioPath}")
    return AudioPath