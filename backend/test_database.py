from app.database.db import (
    initialize_database,
    list_documents,
    get_all_chunks
)

print("Initializing database...")

initialize_database()

print("Database initialized successfully!")

print("\nUploaded documents:")
print(list_documents())

print("\nStored chunks:")
print(get_all_chunks())

print("\nDatabase test completed!")
