
from src.pdf_processor import extract_text_from_pdf
from src.text_chunker import create_chunks
from src.vector_store import create_vector_store
from src.qa_engine import answer_question

# Load PDF
pages = extract_text_from_pdf("data/Sample.pdf")

# Create chunks
chunks = create_chunks(pages)

# Build vector database
vector_store = create_vector_store(chunks)

# Ask a question
question = "Explain Amdahl's law and its maximum speedup."

result = answer_question(vector_store, question)

print("\nQUESTION:")
print(question)

print("\nGENERATED ANSWER:")
print(result["answer"])

print("\nSOURCE PAGES:")
print(result["sources"])
