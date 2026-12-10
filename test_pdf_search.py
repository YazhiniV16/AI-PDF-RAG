from src.embedding_generator import generate_embeddings
from src.vector_store import search_similar_chunks

# 1. Ask a question
query = "What is AWS Glue and what is it used for?"

# 2. Convert the question into an embedding
query_embedding = generate_embeddings([query])[0]

# 3. Search ChromaDB for relevant chunks
results = search_similar_chunks(
    query_embedding,
    top_k=5
)

# 4. Display the search results
for i, (document, metadata, distance) in enumerate(
    zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ),
    start=1
):
    print(f"\nResult {i}")
    print("Page Number:", metadata["page_number"])
    print("Distance:", distance)
    print("Content:", document)
    print("-" * 60)
    