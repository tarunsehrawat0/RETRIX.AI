
"""FAISS vector database for RETRIX AI."""

import faiss
import numpy as np


class FAISSVectorStore:
    """Store and search document embeddings using FAISS."""

    def __init__(self, dimension):
        if dimension <= 0:
            raise ValueError("Embedding dimension must be positive.")

        self.dimension = dimension
        self.index = faiss.IndexFlatIP(dimension)
        self.documents = []

    def add_documents(self, documents, vectors):
        """Add document embeddings and their metadata to FAISS."""

        if len(documents) == 0:
            return

        vectors = np.asarray(vectors, dtype=np.float32)

        if vectors.ndim != 2:
            raise ValueError("Vectors must be a 2D array.")

        if vectors.shape[1] != self.dimension:
            raise ValueError("Vector dimension does not match index.")

        if len(documents) != len(vectors):
            raise ValueError(
                "Number of documents and vectors must be equal."
            )

        self.index.add(vectors)
        self.documents.extend(documents)

    def search(self, query_vector, top_k=5):
        """Find the most similar documents to a query vector."""

        if self.index.ntotal == 0:
            return []

        query_vector = np.asarray(
            query_vector, dtype=np.float32
        )

        if query_vector.ndim == 1:
            query_vector = query_vector.reshape(1, -1)

        if query_vector.shape[1] != self.dimension:
            raise ValueError("Query vector dimension mismatch.")

        top_k = min(top_k, self.index.ntotal)

        scores, indices = self.index.search(query_vector, top_k)

        results = []

        for score, index in zip(scores[0], indices[0]):
            if index == -1:
                continue

            result = self.documents[int(index)].copy()
            result["vector_score"] = float(score)
            results.append(result)

        return results

    def clear(self):
        """Remove all stored vectors and documents."""

        self.index.reset()
        self.documents.clear()