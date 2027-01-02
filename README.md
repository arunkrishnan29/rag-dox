# rag-dox: Local Document AI Assistant

A command-line Retrieval-Augmented Generation (RAG) application that answers questions about your own documents. It runs fully on your machine using **Ollama (Qwen2.5 7B)**, **BM25** retrieval and **SQLite**, so document content is not sent to any cloud service.

## Features

- Upload **PDF, DOCX and TXT** documents
- Text extraction with page numbers preserved for PDFs
- Overlapping, word-boundary-aware chunking (1000 characters, 150 overlap)
- Duplicate detection using **SHA-256** file hashing
- Keyword-based ranking of chunks with **BM25** (top 3)
- Answers with sources: document name, page, chunk ID and BM25 score
- Prompt rules that restrict answers to the retrieved context and treat document text as untrusted
- List and delete documents (chunks are removed by cascading delete)

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python |
| LLM | Qwen2.5 7B, served locally by Ollama |
| Retrieval | BM25 (`rank-bm25`) |
| Storage | SQLite and local file system |
| Parsing | PyMuPDF, python-docx |
| Interface | Terminal menu |

## How It Works

```mermaid
flowchart LR
    A[Document] --> B[SHA-256 check]
    B --> C[Extract text]
    C --> D[Chunk]
    D --> E[(SQLite)]
    Q[Question] --> F[BM25 ranking]
    E --> F
    F --> G[Top 3 chunks + rules]
    G --> H[Qwen2.5 via Ollama]
    H --> I[Answer + sources]
```

## Project Structure

```
rag-dox/
├── backend/
│   ├── app/
│   │   ├── cli/menu.py              # Main application menu
│   │   ├── database/db.py           # SQLite schema and queries
│   │   ├── services/
│   │   │   ├── document_loader.py   # PDF, DOCX, TXT extraction
│   │   │   ├── text_chunker.py      # Chunking with overlap
│   │   │   ├── document_service.py  # Upload pipeline
│   │   │   ├── retrieval_service.py # BM25 ranking
│   │   │   ├── rag_service.py       # Prompt building and answers
│   │   │   └── ollama_service.py    # Ollama client
│   │   └── main.py                  # Plain chat with the model (no documents)
│   ├── test_*.py                    # Manual test scripts
│   └── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or later (developed on 3.14)
- [Ollama](https://ollama.com) installed and running on `localhost:11434`

### Installation

```bash
git clone https://github.com/arunkrishnan29/rag-dox.git
cd rag-dox/backend

python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

ollama pull qwen2.5:7b
```

### Run

From the `backend` folder:

```bash
python -m app.cli.menu
```

## Usage

```
1. Upload document
2. Ask questions
3. List uploaded documents
4. Delete document
5. Exit
```

Choose **1** and enter a file path, then choose **2** and ask a question about the uploaded content.

## Testing

The test files are manual scripts that print their results. They expect a sample file at `backend/data/test/sample.txt` (the `data/` folder is not committed, so create your own). Run from `backend`:

```bash
python test_loader.py
python test_chunker.py
python test_retrieval.py
python test_database.py
python test_document_service.py
python test_rag.py              # requires Ollama
```

## Known Limitations

- With very few chunks (for example, one short document), BM25 scores can be zero or negative, so no result is returned.
- Retrieval matches keywords, not meaning, so synonyms may be missed.
- Scanned or image-only PDFs are not supported (no OCR).
- DOCX extraction reads paragraphs only, not tables.

## Future Improvements

- Embedding-based or hybrid retrieval
- OCR support
- REST API and web interface
- Automated tests with `pytest`

## Author

**Arunkrishnan M**, B.E. Cyber Security
