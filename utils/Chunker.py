def ChunkTranscript(TranscriptList):
    """
    Converts a list of transcript entries into standardized chunks.
    Each entry must have 'text' and 'start' keys.
    Returns a list of dicts with 'Content' and 'Source'.
    """
    Chunks = []
    for entry in TranscriptList:
        Chunks.append({
            "Content": entry["text"],
            "Source": f"{entry['start']:.2f}s"
        })
    return Chunks