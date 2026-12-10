
from src.pdf_processor import extract_text_from_pdf
from src.text_chunker import split_text_into_chunks
from src.embedding_generator import generate_embeddings
from src.vector_store import store_embeddings, collection


PDF_PATH = "data/uploads/sample.pdf"

BATCH_SIZE = 100
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100


def ingest_pdf():

    print("Starting PDF ingestion...")

    pages = extract_text_from_pdf(PDF_PATH)

    print("Total PDF pages:", len(pages))

    all_chunks = []
    all_metadata = []

    # Create chunks while preserving page numbers
    for page in pages:

        page_number = page["page_number"]
        page_text = page["text"]

        if not page_text.strip():
            continue

        chunks = split_text_into_chunks(
            page_text,
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        )

        for chunk_index, chunk in enumerate(chunks):

            if not chunk.strip():
                continue

            all_chunks.append(chunk)

            all_metadata.append({
                "page_number": page_number,
                "chunk_index": chunk_index,
                "source": "sample.pdf"
            })

    total_chunks = len(all_chunks)

    print("Total chunks created:", total_chunks)
    print("Already stored chunks:", collection.count())

    # Process in batches
    for start in range(0, total_chunks, BATCH_SIZE):

        end = min(start + BATCH_SIZE, total_chunks)

        batch_chunks = all_chunks[start:end]
        batch_metadata = all_metadata[start:end]

        # Generate the same IDs used by vector_store.py
        batch_ids = [
            f"page_{m['page_number']}_chunk_{m['chunk_index']}"
            for m in batch_metadata
        ]

        # Find which chunks are already stored
        existing_ids = set(
            collection.get(ids=batch_ids)["ids"]
        )

        # Keep only chunks that are not yet stored
        missing = [
            i for i, chunk_id in enumerate(batch_ids)
            if chunk_id not in existing_ids
        ]

        if not missing:
            print(f"Skipping chunks {start + 1} to {end} - already stored")
            continue

        new_chunks = [batch_chunks[i] for i in missing]
        new_metadata = [batch_metadata[i] for i in missing]

        print(
            f"Processing chunks {start + 1} to {end} "
            f"of {total_chunks} "
            f"({len(new_chunks)} new chunks)"
        )

        embeddings = generate_embeddings(new_chunks)

        store_embeddings(
            new_chunks,
            embeddings,
            new_metadata
        )

    print("\nPDF ingestion completed successfully!")
    print("Total records in ChromaDB:", collection.count())


if __name__ == "__main__":
    ingest_pdf()
