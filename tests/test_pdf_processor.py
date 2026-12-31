
from src.pdf_processor import extract_text_from_pdf

pdf_path = "data/sample.pdf"

pages = extract_text_from_pdf(pdf_path)

print("PDF processed successfully!")
print("Pages containing text:", len(pages))

print("\nFirst page preview:")
print(pages[0]["text"][:500])
