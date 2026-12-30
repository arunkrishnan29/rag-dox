from app.database.db import initialize_database, list_documents
from app.services.document_service import upload_document

initialize_database()

file_path = "data/test/sample.txt"

try:
    result = upload_document(file_path)

    print("\nUPLOAD RESULT")
    print("--------------------")

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\nDATABASE DOCUMENTS")
    print("--------------------")

    for document in list_documents():
        print(document)

except Exception as error:
    print(f"Upload failed: {error}")
