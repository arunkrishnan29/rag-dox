
from app.services.document_loader import load_document
from app.services.text_chunker import chunk_document
from app.services.rag_service import answer_question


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


# Step 4: Run complete RAG pipeline
result = answer_question(
    question=question,
    chunks=chunks,
    top_k=3,
    document_name="sample.txt"
)


# Step 5: Display answer
print("\n" + "=" * 55)
print("           DOCUMENT AI - RAG RESULTS")
print("=" * 55)

print("\nQUESTION:")
print(question)

print("\nAI ANSWER:")
print(result["answer"])

print("\nSOURCES:")

for source in result["sources"]:

    print(f"\nDocument: {source['document_name']}")
    print(f"Document ID: {source['document_id']}")
    print(f"Page: {source['page']}")
    print(f"Chunk ID: {source['chunk_id']}")
    print(f"BM25 Score: {source['score']:.4f}")

print("\n" + "=" * 55)
