
from src.vector_store import collection

# Check total stored records
total_records = collection.count()

print("Total records in ChromaDB:", total_records)

# Retrieve three sample records
results = collection.get(
    limit=3,
    include=["documents", "metadatas"]
)

print("\nSample stored documents:\n")

for document, metadata in zip(
    results["documents"],
    results["metadatas"]
):
    print("Document:", document[:200])
    print("Page Number:", metadata["page_number"])
    print("Source:", metadata["source"])
    print("---------------------------")
