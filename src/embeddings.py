
from sentence_transformers import SentenceTransformer


# Load local embedding model
_embedding_model = None


def get_embedding_model():

    global _embedding_model

    if _embedding_model is None:
        _embedding_model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

    return _embedding_model


def generate_embeddings(chunks: list[dict]):

    embedding_model = get_embedding_model()

    texts = [chunk["text"] for chunk in chunks]

    vectors = embedding_model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    return vectors
