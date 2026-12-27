from pypdf import PdfReader

PDF_FILE = "Cochin_University_MSc_DS_Syllabus_2026.pdf"

reader = PdfReader(PDF_FILE)

print("Total Pages:" , len(reader.pages))

page_text = reader.pages[4].extract_text()

print("Text of page 5:")
print(page_text if page_text else "No extractable text found on page 5.")
