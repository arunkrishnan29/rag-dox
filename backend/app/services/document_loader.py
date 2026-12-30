
from pathlib import Path
import pymupdf
from docx import Document


SUPPORTED_FORMATS = {".pdf", ".docx", ".txt"}


def load_document(file_path: str) -> list[dict]:
    """
    Extract text from PDF, DOCX or TXT.

    Returns a list containing extracted text
    and its corresponding page number when available.
    """

    path = Path(file_path)

    # Check whether the file exists
    if not path.exists():
        raise FileNotFoundError(
            f"Document not found: {path}"
        )

    if not path.is_file():
        raise ValueError("The supplied path is not a file.")

    # Check supported file format
    extension = path.suffix.lower()

    if extension not in SUPPORTED_FORMATS:
        raise ValueError(
            f"Unsupported format: {extension}. "
            "Supported formats: PDF, DOCX, TXT."
        )

    pages = []

    # PDF extraction
    if extension == ".pdf":

        with pymupdf.open(path) as pdf:

            for page_number, page in enumerate(pdf, start=1):

                text = page.get_text("text").strip()

                if text:
                    pages.append({
                        "page": page_number,
                        "text": text
                    })

    # DOCX extraction
    elif extension == ".docx":

        document = Document(path)

        text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        ).strip()

        if text:
            pages.append({
                "page": None,
                "text": text
            })

    # TXT extraction
    elif extension == ".txt":

        text = path.read_text(
            encoding="utf-8"
        ).strip()

        if text:
            pages.append({
                "page": None,
                "text": text
            })

    # Check whether text was extracted
    if not pages:
        raise ValueError(
            "No readable text found in the document. "
            "The PDF may be scanned or the document may be empty."
        )

    return pages
