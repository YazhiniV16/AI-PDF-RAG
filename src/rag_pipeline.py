
from src.embedding_generator import generate_embeddings
from src.vector_store import search_similar_chunks
from src.llm import generate_answer


def ask_question(question, document_id=None):

    # Step 1: Generate embedding for the question
    query_embedding = generate_embeddings([question])[0]

    # Step 2: Search for relevant PDF chunks
    results = search_similar_chunks(
        query_embedding,
        top_k=5,
        document_id=document_id
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    if not documents:
        return {
            "answer": "No relevant information found in the uploaded PDF.",
            "sources": []
        }

    # Step 3: Combine retrieved chunks as context
    context = "\n\n".join(documents)

    # Step 4: Generate the answer
    answer = generate_answer(question, context)

    # Step 5: Collect unique source pages
    sources = []

    for metadata in metadatas:
        source_info = {
            "filename": metadata.get("source", "Unknown"),
            "page_number": metadata.get("page_number", "Unknown")
        }

        if source_info not in sources:
            sources.append(source_info)

    # Step 6: Return answer and sources
    return {
        "answer": answer,
        "sources": sources
    }
