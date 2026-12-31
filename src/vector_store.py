
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings

from src.embeddings import get_embedding_model


class LocalEmbeddings(Embeddings):

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        model = get_embedding_model()

        vectors = model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=True
        )

        return vectors.tolist()

    def embed_query(self, text: str) -> list[float]:
        model = get_embedding_model()

        vector = model.encode(
            text,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return vector.tolist()


def create_vector_store(chunks: list[dict]):

    embedding_model = LocalEmbeddings()

    documents = []

    for chunk in chunks:
        document = Document(
            page_content=chunk["text"],
            metadata={
                "chunk_id": chunk["chunk_id"]
            }
        )

        documents.append(document)

    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embedding_model,
        ids=[str(chunk["chunk_id"]) for chunk in chunks],
        collection_name="document_collection",
        persist_directory="chroma_db",
        collection_metadata={"hnsw:space": "cosine"}
    )

    return vector_store
