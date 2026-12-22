
def split_text(
    text,
    chunk_size=1000,
    chunk_overlap=200
):
    """
    Split extracted document text into smaller chunks.

    Args:
        text: Extracted document text.
        chunk_size: Maximum characters per chunk.
        chunk_overlap: Characters shared between chunks.

    Returns:
        A list containing text chunks.
    """

    # Validate input settings
    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "Overlap must be non-negative and smaller than chunk size."
        )

    # Handle empty documents
    if not text or not text.strip():
        return []

    chunks = []

    # Calculate how far to move for each new chunk
    step = chunk_size - chunk_overlap

    # Generate chunks
    for start in range(0, len(text), step):

        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        # Stop when the end of the document is reached
        if end >= len(text):
            break

    return chunks
