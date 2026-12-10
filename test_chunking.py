
from src.text_chunker import split_text_into_chunks

text = """
AWS Glue is a serverless data integration service.
It helps users discover, prepare, and combine data.
AWS Glue supports ETL operations.
It integrates with Amazon S3 and Amazon Redshift.
AWS Glue uses crawlers to discover data schemas.
"""

chunks = split_text_into_chunks(
    text,
    chunk_size=100,
    chunk_overlap=20
)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):

    print(f"\nChunk {i}:")
    print(chunk)
