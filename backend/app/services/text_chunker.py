
def chunk_document(
    pages: list[dict],
    chunk_size: int = 1000,
    overlap: int = 150
) -> list[dict]:

    """
    Split extracted document text into smaller chunks.

    Each chunk preserves its original page number.
    """

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be smaller than chunk size."
        )

    chunks = []
    chunk_index = 0

    for page_data in pages:

        text = page_data["text"].strip()
        page_number = page_data.get("page")

        if not text:
            continue

        start = 0

        while start < len(text):

            end = min(start + chunk_size, len(text))

            # Find a word boundary
            if end < len(text):
                boundary = text.rfind(" ", start, end)

                if boundary > start:
                    end = boundary

            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "chunk_id": chunk_index,
                    "page": page_number,
                    "text": chunk_text
                })

                chunk_index += 1

            if end >= len(text):
                break

            # Retain overlapping content
            next_start = end - overlap

            space_position = text.find(" ", next_start, end)

            if space_position != -1:
                next_start = space_position + 1

            start = max(next_start, start + 1)

    return chunks
