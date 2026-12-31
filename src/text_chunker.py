
def create_chunks(
    text: str,
    chunk_size: int = 500,
    chunk_overlap: int = 100
) -> list[dict]:

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("Overlap must be non-negative and smaller than chunk size.")

    chunks = []
    chunk_id = 0
    start = 0

    while start < len(text):

        end = start + chunk_size
        chunk_text = text[start:end].strip()

        if chunk_text:
            chunks.append({
                "chunk_id": chunk_id,
                "text": chunk_text
            })

            chunk_id += 1

        if end >= len(text):
            break

        start += chunk_size - chunk_overlap

    return chunks
