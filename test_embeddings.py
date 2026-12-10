
from src.embedding_generator import generate_embeddings

sentences = [
    "AWS Glue is an ETL service.",
    "AWS Glue is used for data integration.",
    "Python is a programming language."
]

embeddings = generate_embeddings(sentences)

print("Number of sentences:", len(sentences))
print("Embedding shape:", embeddings.shape)

print("\nFirst sentence embedding:")
print(embeddings[0])
