import fitz

def extract_pdf_pages(file_path: str):
    doc = fitz.open(file_path)
    pages = {}

    for i, page in enumerate(doc):
        text = page.get_text()
        pages[i + 1] = text

    return pages
