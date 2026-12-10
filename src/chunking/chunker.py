def chunk_text(text, chunk_size=500, overlap=50):
    # -> Validate chunk size.
    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than 0.")
    # -> Overlap must be smaller than chunk size.
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be non-negative and smaller than chunk size.")
    chunks = []  # -> Stores generated chunks.
    start = 0  # -> Starting position of the first chunk.
    while start < len(text):
        end = start + chunk_size  # -> Calculates ending position.
        chunk = text[start:end]  # -> Extracts a portion of text.
        if chunk.strip():
            chunks.append(chunk)  # -> Saves non-empty chunks.
        start += chunk_size - overlap  # -> Moves forward with overlap.
    return chunks  # -> Returns all chunks.
