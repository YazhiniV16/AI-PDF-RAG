
import pymupdf
import uuid

from src.text_chunker import split_text_into_chunks
from src.embedding_generator import generate_embeddings
from src.vector_store import store_uploaded_embeddings


def process_uploaded_pdf(pdf_file, batch_size=100):
    """
    Extract, chunk, embed and store an uploaded PDF.
    """

    # Generate a unique ID for this document
    document_id = str(uuid.uuid4())

    # Open uploaded PDF from memory
    pdf_document = pymupdf.open(
        stream=pdf_file.getvalue(),
        filetype="pdf"
    )

    all_chunks = []
    all_metadatas = []

    # Extract text page by page
    for page_number, page in enumerate(
        pdf_document,
        start=1
    ):

        page_text = page.get_text("text") or ""

        if not page_text.strip():
            continue

        # Split page text into chunks
        chunks = split_text_into_chunks(
            page_text,
            chunk_size=500,
            chunk_overlap=100
        )

        # Save chunks and metadata
        for chunk_index, chunk in enumerate(chunks):

            all_chunks.append(chunk)

            all_metadatas.append({
                "document_id": document_id,
                "page_number": page_number,
                "chunk_index": chunk_index,
                "source": pdf_file.name
            })

    # Get total pages before closing the PDF
    total_pages = len(pdf_document)

    pdf_document.close()

    if not all_chunks:
        raise ValueError(
            "No extractable text found in this PDF."
        )

    # Process chunks in batches
    for start in range(0, len(all_chunks), batch_size):

        end = start + batch_size

        batch_chunks = all_chunks[start:end]
        batch_metadatas = all_metadatas[start:end]

        # Generate embeddings
        embeddings = generate_embeddings(batch_chunks)

        # Store in ChromaDB
        store_uploaded_embeddings(
            batch_chunks,
            embeddings,
            batch_metadatas
        )

    
    return {
    "document_id": document_id,
    "total_pages": total_pages,
    "total_chunks": len(all_chunks),
    "filename": pdf_file.name
}
