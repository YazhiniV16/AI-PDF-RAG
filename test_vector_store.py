
from src.embedding_generator import generate_embeddings
from src.vector_store import store_embeddings, search_similar_chunks


documents = [
    "AWS Glue is a serverless data integration service.",
    "AWS Glue Crawler discovers data schemas.",
    "Amazon Redshift is a cloud data warehouse.",
    "Python is a programming language."
]


# Generate document embeddings
embeddings = generate_embeddings(documents)


# Store documents and embeddings
store_embeddings(documents, embeddings)


# Search query
query = "What is AWS Glue used for?"


# Generate query embedding
query_embedding = generate_embeddings([query])[0]


# Search ChromaDB
results = search_similar_chunks(query_embedding, top_k=3)


# Display results
print("\nSearch Results:\n")

for document in results["documents"][0]:
    print(document)
    print("-----------------------")
