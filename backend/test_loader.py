
from app.services.document_loader import load_document

file_path = "data/test/sample.txt"

pages = load_document(file_path)

print("\nDOCUMENT EXTRACTION RESULT")
print("=" * 40)

for item in pages:
    print("Page:", item["page"])
    print("Content:")
    print(item["text"])
    print("-" * 40)
