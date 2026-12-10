
from src.pdf_processor import extract_text_from_pdf
from src.text_chunker import split_text_into_chunks

# Step 1: PDF file location
pdf_path = "data/uploads/sample.pdf"

# Step 2: Extract text from PDF
pages = extract_text_from_pdf(pdf_path)

print("Total PDF pages:", len(pages))

# Step 3: Combine text from all pages
full_text = ""

for page in pages:
    full_text += page["text"] + "\n"

print("Total characters extracted:", len(full_text))

# Step 4: Split extracted text into chunks
chunks = split_text_into_chunks(
    full_text,
    chunk_size=500,
    chunk_overlap=100
)

# Step 5: Display total chunks
print("Total chunks generated:", len(chunks))

# Step 6: Display first 5 chunks
for i, chunk in enumerate(chunks[:5], start=1):

    print(f"\n--- Chunk {i} ---")
    print(chunk[:300])
