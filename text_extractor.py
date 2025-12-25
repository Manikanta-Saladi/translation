import fitz  # PyMuPDF

def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    pages_text = {}

    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text("text")
        pages_text[page_num + 1] = text.strip()

    return pages_text

# Example
#gb_text = extract_text_from_pdf(r"C:\Users\manik\Downloads\403064000GB-25.12-Rev.A.pdf")
#no_text = extract_text_from_pdf(r"C:\Users\manik\Downloads\403064008NO-25.12-Rev.A.pdf")
#print(gb_text)
#print(no_text)
