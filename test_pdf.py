
from src.pdf_processor import extract_text_from_pdf

pdf_path = "data/uploads/sample.pdf"

pages = extract_text_from_pdf(pdf_path)

print("Total pages extracted:", len(pages))

# Display only the first 5 pages
for page in pages[:5]:
    print("\nPage Number:", page["page_number"])
    print(page["text"][:500])
