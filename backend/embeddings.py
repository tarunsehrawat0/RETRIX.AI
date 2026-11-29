
"""Embedding generation module for RETRIX AI."""

import numpy as np
from sentence_transformers import SentenceTransformer


class EmbeddingModel:
    """Generate vector embeddings for documents and queries."""

    def __init__(
        self,
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    ):
        print(f"Loading embedding model: {model_name}")
        self.model = SentenceTransformer(model_name)
        self.dimension = self.model.get_sentence_embedding_dimension()

    def embed_documents(self, documents):
        """Generate embeddings for a list of document chunks."""

        if not documents:
            return np.empty((0, self.dimension), dtype=np.float32)

        texts = [document["text"] for document in documents]

        vectors = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=False
        )

        return np.asarray(vectors, dtype=np.float32)

    def embed_query(self, query):
        """Generate an embedding for a user question."""

        if not isinstance(query, str) or not query.strip():
            raise ValueError("Query cannot be empty.")

        vector = self.model.encode(
            query,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return np.asarray(vector, dtype=np.float32)