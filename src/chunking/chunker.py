def chunk_text(text, chunk_size=500, overlap=50):
    # Validate chunk size.
    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than 0.")

    # Validate overlap.
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be non-negative and smaller than chunk size."
        )

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]

        if chunk.strip():
            chunks.append(chunk)

        # Stop when the end of the text is reached.
        if end >= len(text):
            break

        start += chunk_size - overlap

    return chunks