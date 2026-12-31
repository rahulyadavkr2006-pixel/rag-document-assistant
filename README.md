# RAG Document Assistant

I built this project to understand how Retrieval-Augmented Generation (RAG) works and how it can be used to ask questions from documents.

The application lets you upload a PDF and ask questions related to its content. Instead of sending the entire document to the language model, it first finds the relevant parts of the document and then uses them to generate an answer.

## What it does

- Upload a PDF document through the Streamlit interface.
- Extract text from the uploaded PDF.
- Split the extracted text into smaller, overlapping chunks.
- Generate embeddings locally using Sentence Transformers.
- Store document embeddings in ChromaDB.
- Retrieve relevant chunks when a question is asked.
- Use Google Gemini to generate answers based on the retrieved content.
- Maintain conversation history so that follow-up questions can be asked.
- Return a response when the document does not contain enough information to answer a question.

## Technologies Used

- Python
- Streamlit
- LangChain
- ChromaDB
- Sentence Transformers
- Google Gemini API
- PyPDF

## How the project works

1. Upload a PDF document.
2. Extract its text using PyPDF.
3. Divide the text into smaller chunks with some overlap.
4. Convert the chunks into vector embeddings using the `all-MiniLM-L6-v2` model.
5. Store the embeddings in ChromaDB.
6. When a user asks a question, search for the most relevant document chunks.
7. Pass the retrieved content and question to Gemini.
8. Display the generated answer in the Streamlit application.

## Project Structure

```text
rag-document-assistant/
│
├── app.py
├── src/
│   ├── config.py
│   ├── pdf_processor.py
│   ├── text_chunker.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── qa_engine.py
│
├── tests/
├── data/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## How to Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/rahulyadavkr2006-pixel/rag-document-assistant.git
cd rag-document-assistant
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

**3. Install the required packages**

```bash
pip install -r requirements.txt
```

**4. Configure the Gemini API key**

Create a `.env` file in the root directory and add:

```env
GOOGLE_API_KEY=your_api_key_here
```

**5. Start the application**

```bash
streamlit run app.py
```

## Notes

- Document embeddings are generated locally, so a separate paid embedding API is not required.
- Google Gemini is used for answer generation and requires an API key.
- The application currently supports text-based PDF documents.

## Future Improvements

- Add support for multiple PDF documents.
- Display source page numbers along with answers.
- Improve document retrieval and answer accuracy.
- Support additional document formats.

## Screenshots

### Application Interface
![App Interface](app-interface.png)

### Question Answering
![Question Answer Part 1](question-answer_part1.png)

![Question Answer Part 2](question-answer_part2.png)
