
"""Document reranking module for RETRIX AI."""

from sentence_transformers import CrossEncoder


class DocumentReranker:
    """Rerank retrieved document chunks using a CrossEncoder."""

    def __init__(
        self,
        model_name="cross-encoder/ms-marco-MiniLM-L-6-v2"
    ):
        print(f"Loading reranker model: {model_name}")
        self.model = CrossEncoder(model_name)

    def rerank(self, query, documents, top_k=3):
        """Sort retrieved documents by query-document relevance."""

        if not documents:
            return []

        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        pairs = [
            [query, document["text"]]
            for document in documents
        ]

        scores = self.model.predict(pairs)

        reranked_results = []

        for document, score in zip(documents, scores):
            result = document.copy()
            result["rerank_score"] = float(score)
            reranked_results.append(result)

        reranked_results.sort(
            key=lambda item: item["rerank_score"],
            reverse=True
        )

        return reranked_results[:top_k]
    