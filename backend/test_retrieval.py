
from app.services.document_loader import load_document
from app.services.text_chunker import chunk_document
from app.services.retrieval_service import retrieve_relevant_chunks


# Step 1: Load document
pages = load_document("data/test/sample.txt")


# Step 2: Generate chunks
chunks = chunk_document(
    pages,
    chunk_size=100,
    overlap=20
)


# Step 3: Ask a question
question = "How many annual leave days do employees receive?"


# Step 4: Retrieve relevant chunks
results = retrieve_relevant_chunks(
    question,
    chunks,
    top_k=3
)


# Step 5: Display results
print("\nBM25 RETRIEVAL RESULTS")
print("=" * 55)

print("Question:", question)

for result in results:

    print(f"\nChunk ID: {result['chunk_id']}")
    print(f"Page: {result['page']}")
    print(f"Score: {result['score']:.4f}")
    print("Content:")
    print(result["text"])

    print("-" * 55)

if not results:
    print("No relevant document content found.")
