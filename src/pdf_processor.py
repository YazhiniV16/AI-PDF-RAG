
import fitz


def extract_text_from_pdf(pdf_path):

    pages = []

    # Open PDF document
    pdf_document = fitz.open(pdf_path)

    # Extract text from each page
    for page_number, page in enumerate(pdf_document, start=1):

        text = page.get_text("text") or ""

        pages.append({
            "page_number": page_number,
            "text": text
        })

    pdf_document.close()

    return pages
