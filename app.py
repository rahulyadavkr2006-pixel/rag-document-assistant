
import streamlit as st
import tempfile
import os

from src.pdf_processor import extract_text_from_pdf
from src.text_chunker import create_chunks
from src.vector_store import create_vector_store
from src.qa_engine import answer_question


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="RAG Document Assistant",
    page_icon="📚",
    layout="wide"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
    .main-title {
        font-size: 2.3rem;
        font-weight: 700;
        color: #4F46E5;
        margin-bottom: 0;
    }

    .subtitle {
        color: #777;
        font-size: 1.05rem;
        margin-bottom: 25px;
    }

    .status-card {
        padding: 15px;
        border-radius: 10px;
        background-color: rgba(128,128,128,0.08);
        margin-bottom: 15px;
    }

    .stButton > button {
        border-radius: 8px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "processed" not in st.session_state:
    st.session_state.processed = False

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "document_name" not in st.session_state:
    st.session_state.document_name = None


# ---------------- FUNCTIONS ----------------

def clear_chat():
    st.session_state.chat_history = []


def reset_document():
    st.session_state.chat_history = []
    st.session_state.processed = False
    st.session_state.vector_store = None
    st.session_state.document_name = None


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">📚 RAG Document Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your intelligent AI-powered PDF question answering assistant.</div>',
    unsafe_allow_html=True
)

st.divider()


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.header("📄 Document")

    uploaded_file = st.file_uploader(
        "Upload your PDF",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.caption(f"File: {uploaded_file.name}")

        if st.button("🚀 Process PDF", use_container_width=True):

            temp_path = None

            with st.spinner("Processing document..."):

                try:
                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=".pdf"
                    ) as temp_file:

                        temp_file.write(uploaded_file.getvalue())
                        temp_path = temp_file.name

                    text = extract_text_from_pdf(temp_path)

                    chunks = create_chunks(text)

                    vector_store = create_vector_store(chunks)

                    st.session_state.vector_store = vector_store
                    st.session_state.processed = True
                    st.session_state.document_name = uploaded_file.name
                    st.session_state.chat_history = []

                    st.success("Document processed successfully!")

                except Exception as e:
                    st.error(f"Processing error: {e}")

                finally:
                    if temp_path and os.path.exists(temp_path):
                        os.remove(temp_path)

    if st.session_state.processed:

        st.divider()

        st.success("Document ready")

        st.caption(
            f"Current PDF: {st.session_state.document_name}"
        )

        st.button(
            "🔄 Reset Document",
            use_container_width=True,
            on_click=reset_document
        )


# ---------------- MAIN AREA ----------------

if not st.session_state.processed:

    st.info(
        "👈 Upload a PDF from the sidebar and click Process PDF to get started."
    )

    st.markdown("### ✨ Features")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("#### 📄 PDF Processing")
        st.caption("Extract and process PDF content.")

    with col2:
        st.markdown("#### 🔍 Smart Retrieval")
        st.caption("Find relevant information using semantic search.")

    with col3:
        st.markdown("#### 🤖 AI Answers")
        st.caption("Get answers grounded in your document.")

else:

    st.markdown("### 💬 Ask your document")

    st.caption(
        f"Currently discussing: {st.session_state.document_name}"
    )

    with st.form("question_form", clear_on_submit=True):

        question = st.text_input(
            "Enter your question",
            placeholder="Ask something about your PDF..."
        )

        submitted = st.form_submit_button(
            "✨ Generate Answer",
            use_container_width=True
        )

    if submitted:

        if question.strip():

            with st.spinner("Searching document and generating answer..."):

                try:
                    result = answer_question(
                        st.session_state.vector_store,
                        question,
                        st.session_state.chat_history
                    )

                    st.session_state.chat_history.append({
                        "question": question,
                        "answer": result["answer"]
                    })

                except Exception as e:
                    st.error(f"Answer generation error: {e}")

        else:
            st.warning("Please enter a question.")

    st.divider()

    # ---------------- CHAT HISTORY ----------------

    col1, col2 = st.columns([5, 1])

    with col1:
        st.markdown("### Conversation")

    with col2:
        st.button(
            "🗑️ Clear",
            on_click=clear_chat,
            use_container_width=True
        )

    if st.session_state.chat_history:

        for chat in st.session_state.chat_history:

            with st.chat_message("user"):
                st.write(chat["question"])

            with st.chat_message("assistant", avatar="📚"):
                st.markdown(chat["answer"])

    else:
        st.caption("Your conversation will appear here.")
