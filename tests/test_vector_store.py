
from src.pdf_processor import extract_text_from_pdf
from src.text_chunker import create_chunks
from src.vector_store import create_vector_store

# Step 1: Extract PDF text
pages = extract_text_from_pdf("data/Sample.pdf")

# Step 2: Create chunks
chunks = create_chunks(pages)

# Step 3: Store chunks in ChromaDB
vector_store = create_vector_store(chunks)

print("Documents stored successfully!")
print("Total chunks stored:", len(chunks))

# Step 4: Perform semantic search
query = "Explain Amdahl's law and speedup."

results = vector_store.similarity_search_with_score(
    query,
    k=3
)

print("\nTop 3 relevant results:\n")

for document, score in results:

    print("Page:", document.metadata["page"])
    print("Distance:", score)
    print("Content:", document.page_content[:300])
    print("-" * 60)
