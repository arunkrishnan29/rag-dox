
from app.services.document_loader import load_document
from app.services.text_chunker import chunk_document

# Load sample document
pages = load_document("data/test/sample.txt")

# Generate chunks
chunks = chunk_document(
    pages,
    chunk_size=100,
    overlap=20
)

print("\nDOCUMENT CHUNKING RESULT")
print("=" * 50)

for chunk in chunks:

    print(f"\nChunk ID: {chunk['chunk_id']}")
    print(f"Page: {chunk['page']}")
    print(f"Content: {chunk['text']}")

    print("-" * 50)

print(f"\nTotal chunks generated: {len(chunks)}")

