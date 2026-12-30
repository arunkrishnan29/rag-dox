import hashlib
import shutil
import uuid
from pathlib import Path

from app.services.document_loader import load_document
from app.services.text_chunker import chunk_document

from app.database.db import (
    insert_document,
    find_document_by_hash
)


BASE_DIR = Path(__file__).resolve().parents[2]

DOCUMENTS_DIR = BASE_DIR / "data" / "documents"


def calculate_sha256(file_path: Path) -> str:
    """Calculate a unique SHA-256 hash for a file."""

    sha256 = hashlib.sha256()

    with file_path.open("rb") as file:
        for block in iter(lambda: file.read(65536), b""):
            sha256.update(block)

    return sha256.hexdigest()


def upload_document(file_path: str) -> dict:
    """Process and store an uploaded document."""

    source_path = Path(file_path).expanduser().resolve()

    # 1. Validate the source file.
    if not source_path.exists() or not source_path.is_file():
        raise FileNotFoundError(
            f"Document not found: {source_path}"
        )

    # 2. Calculate the document hash.
    file_hash = calculate_sha256(source_path)

    # 3. Check whether this document already exists.
    existing_document = find_document_by_hash(file_hash)

    if existing_document:
        return {
            "success": True,
            "duplicate": True,
            "document_id": existing_document["id"],
            "filename": existing_document["filename"],
            "message": "This document has already been uploaded."
        }

    # 4. Create the storage directory.
    DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)

    # 5. Generate a unique stored filename.
    stored_filename = (
        f"{uuid.uuid4().hex}{source_path.suffix.lower()}"
    )

    destination_path = DOCUMENTS_DIR / stored_filename

    try:
        # 6. Copy the original file into project storage.
        shutil.copy2(source_path, destination_path)

        # 7. Extract text from the document.
        pages = load_document(str(destination_path))

        # 8. Split extracted text into chunks.
        chunks = chunk_document(
            pages,
            chunk_size=1000,
            overlap=150
        )

        if not chunks:
            raise ValueError("No readable text chunks found.")

        # 9. Save document information and chunks in SQLite.
        document_id = insert_document(
            filename=source_path.name,
            stored_filename=stored_filename,
            file_path=destination_path,
            sha256=file_hash,
            chunks=chunks
        )

        return {
            "success": True,
            "duplicate": False,
            "document_id": document_id,
            "filename": source_path.name,
            "pages_extracted": len(pages),
            "chunks_created": len(chunks),
            "message": "Document uploaded successfully."
        }

    except Exception:
        # Remove the copied file if processing or database storage fails.
        destination_path.unlink(missing_ok=True)
        raise
