from pathlib import Path

from app.database.db import (
    initialize_database,
    list_documents,
    get_all_chunks,
    delete_document
)

from app.services.document_service import upload_document
from app.services.rag_service import answer_question


def upload_menu():
    """Upload a document through the terminal."""

    print("\n========== UPLOAD DOCUMENT ==========")

    file_path = input("Enter document path: ").strip()

    if not file_path:
        print("Please provide a file path.")
        return

    try:
        result = upload_document(file_path)

        print("\nUPLOAD RESULT")
        print("------------------------------------")

        for key, value in result.items():
            print(f"{key}: {value}")

    except Exception as error:
        print(f"\nUpload failed: {error}")


def ask_question_menu():
    """Ask questions about uploaded documents."""

    print("\n========== ASK DOCUMENT AI ==========")

    chunks = get_all_chunks()

    if not chunks:
        print("No documents uploaded yet.")
        return

    print(f"Available document chunks: {len(chunks)}")

    question = input("\nEnter your question: ").strip()

    if not question:
        print("Question cannot be empty.")
        return

    try:
        print("\nSearching documents and generating answer...")

        result = answer_question(
            question=question,
            chunks=chunks,
            top_k=3
        )

        print("\n========== AI ANSWER ==========")
        print(result["answer"])

        print("\n========== SOURCES ==========")

        if not result["sources"]:
            print("No relevant sources found.")

        for source in result["sources"]:
            print(f"\nDocument: {source['document_name']}")
            print(f"Document ID: {source['document_id']}")
            print(f"Page: {source['page']}")
            print(f"Chunk ID: {source['chunk_id']}")
            print(f"BM25 Score: {source['score']:.4f}")

    except Exception as error:
        print(f"\nQuestion processing failed: {error}")


def list_documents_menu():
    """Display uploaded documents."""

    print("\n========== UPLOADED DOCUMENTS ==========")

    documents = list_documents()

    if not documents:
        print("No documents uploaded yet.")
        return

    for document in documents:
        print("\n------------------------------------")
        print(f"ID: {document['id']}")
        print(f"Filename: {document['filename']}")
        print(f"Uploaded: {document['uploaded_at']}")


def delete_document_menu():
    """Delete a document and its stored chunks."""

    print("\n========== DELETE DOCUMENT ==========")

    documents = list_documents()

    if not documents:
        print("No documents available to delete.")
        return

    for document in documents:
        print(
            f"ID: {document['id']} | "
            f"Filename: {document['filename']}"
        )

    document_id = input("\nEnter document ID to delete: ").strip()

    if not document_id.isdigit() or int(document_id) <= 0:
        print("Please enter a valid document ID.")
        return

    document_id = int(document_id)

    confirmation = input(
        f"Are you sure you want to delete document {document_id}? (y/n): "
    ).strip().lower()

    if confirmation != "y":
        print("Deletion cancelled.")
        return

    try:
        file_path = delete_document(document_id)

        if file_path is None:
            print("Document ID not found.")
            return

        stored_file = Path(file_path)

        if stored_file.exists():
            stored_file.unlink()

        print("Document and its chunks deleted successfully.")

    except Exception as error:
        print(f"Deletion failed: {error}")


def run_menu():
    """Run the main terminal application."""

    initialize_database()

    while True:

        print("\n")
        print("=" * 48)
        print("             DOCUMENT AI ASSISTANT")
        print("=" * 48)

        print("1. Upload document")
        print("2. Ask questions")
        print("3. List uploaded documents")
        print("4. Delete document")
        print("5. Exit")

        print("=" * 48)

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            upload_menu()

        elif choice == "2":
            ask_question_menu()

        elif choice == "3":
            list_documents_menu()

        elif choice == "4":
            delete_document_menu()

        elif choice == "5":
            print("\nThank you for using Document AI Assistant!")
            break

        else:
            print("\nInvalid choice. Please select 1-5.")


if __name__ == "__main__":
    run_menu()