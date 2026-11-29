"""BM25 search utilities."""
import re
from rank_bm25 import BM25Okapi


def tokenize(text):

    return re.findall(
        r"\b\w+\b",
        text.lower()
    )


class BM25Retriever:

    def __init__(self, documents):

        self.documents = documents

        self.tokenized_documents = [
            tokenize(document["text"])
            for document in documents
        ]

        self.bm25 = (
            BM25Okapi(self.tokenized_documents)
            if self.tokenized_documents
            else None
        )

    def search(self, query, top_k=5):

        if top_k <= 0 or self.bm25 is None:
            return []

        query_tokens = tokenize(query)

        scores = self.bm25.get_scores(query_tokens)

        ranked_indices = sorted(
            range(len(scores)),
            key=lambda index: scores[index],
            reverse=True
        )

        results = []

        for index in ranked_indices[:top_k]:

            result = self.documents[index].copy()

            result["score"] = float(scores[index])
            result["search_method"] = "bm25"

            results.append(result)

        return results