


import chromadb

# Connect to persistent ChromaDB
client = chromadb.PersistentClient(
    path="data/chroma_db"
)

# Connect to existing collection
collection = client.get_or_create_collection(
    name="aws_glue_pdf_chunks"
)


def store_embeddings(chunks, embeddings, metadatas):
    """
    Store text chunks, embeddings and metadata.
    Used by the original PDF ingestion process.
    """

    ids = [
        f"page_{metadata['page_number']}_chunk_{metadata['chunk_index']}"
        for metadata in metadatas
    ]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    print(f"Stored {len(chunks)} chunks successfully.")


def store_uploaded_embeddings(chunks, embeddings, metadatas):
    """
    Store uploaded PDF chunks using unique IDs.
    """

    ids = [
        f"{metadata['document_id']}_page_{metadata['page_number']}_chunk_{metadata['chunk_index']}"
        for metadata in metadatas
    ]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    print(f"Stored {len(chunks)} uploaded PDF chunks successfully.")


def search_similar_chunks(query_embedding, top_k=3, document_id=None):
    """
    Search for relevant chunks.
    Optionally restrict the search to one uploaded PDF.
    """

    if collection.count() == 0:
        raise ValueError("The vector database is empty.")

    query_parameters = {
        "query_embeddings": [query_embedding.tolist()],
        "n_results": min(top_k, collection.count())
    }

    if document_id:
        query_parameters["where"] = {
            "document_id": document_id
        }

    results = collection.query(**query_parameters)

    return results
