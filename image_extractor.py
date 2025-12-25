import fitz  # PyMuPDF
def extract_images_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    image_info = {}

    for page_num in range(len(doc)):
        page = doc[page_num]
        images = page.get_images(full=True)
        image_info[page_num + 1] = len(images)

    return image_info
# Example
gb_images = extract_images_from_pdf(r"C:\Users\manik\Downloads\403064000GB-25.12-Rev.A.pdf")
fr_images = extract_images_from_pdf(r"C:\Users\manik\Downloads\403064008NO-25.12-Rev.A.pdf")