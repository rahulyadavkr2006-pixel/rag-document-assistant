
from src.pdf_processor import extract_text_from_pdf
from src.text_chunker import create_chunks

pdf_path = "data/Sample.pdf"

pages = extract_text_from_pdf(pdf_path)

chunks = create_chunks(pages)

print("Chunking successful!")
print("Total pages:", len(pages))
print("Total chunks:", len(chunks))

print("\nFirst chunk:")
print(chunks[0])

print("\nLast chunk:")
print(chunks[-1])
