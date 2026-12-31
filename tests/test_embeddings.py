
from src.pdf_processor import extract_text_from_pdf
from src.text_chunker import create_chunks
from src.embeddings import get_embedding_model

# Extract PDF
pages = extract_text_from_pdf("data/Sample.pdf")

# Create chunks
chunks = create_chunks(pages)

# Initialize embedding model
embedding_model = get_embedding_model()

# Test embedding on first 3 chunks only
texts = [chunk["text"] for chunk in chunks[:3]]

vectors = embedding_model.embed_documents(texts)

print("Embedding generation successful!")
print("Number of embeddings:", len(vectors))
print("Vector dimensions:", len(vectors[0]))
print("First 5 values:", vectors[0][:5])
