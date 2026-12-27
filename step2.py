from pypdf import PdfReader

PDF_FILE = "Cochin_University_MSc_DS_Syllabus_2026.pdf"

reader = PdfReader(PDF_FILE)

pages = []

for i, page in enumerate(reader.pages):
    text = page.extract_text()

    if text.strip():
        pages.append({
            "page": i + 1,
            "text": text
        })


print("Pages with text:", len(pages))

if pages:
    longest_page = max(pages, key=lambda item: len(item["text"]))

    print("Longest page number:", longest_page["page"])
    print("Longest page text length:", len(longest_page["text"]))
else:
    print("No pages with extractable text were found.")
