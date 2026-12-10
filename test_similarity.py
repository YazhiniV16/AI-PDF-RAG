
from src.embedding_generator import generate_embeddings
from sklearn.metrics.pairwise import cosine_similarity

sentences = [
    "AWS Glue is an ETL service.",
    "AWS Glue is used for data integration.",
    "Python is a programming language."
]

embeddings = generate_embeddings(sentences)

similarity = cosine_similarity(embeddings)

print("Similarity Matrix:\n")
print(similarity)

print("\nAWS Glue sentence similarity:")
print(similarity[0][1])

print("\nAWS Glue and Python similarity:")
print(similarity[0][2])
