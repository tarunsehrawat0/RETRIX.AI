"""Hybrid search utilities."""
def reciprocal_rank_fusion(
    result_lists,
    k=60
):
    """
    Combine ranked search results using RRF.
    """

    fused_scores = {}
    stored_results = {}

    for results in result_lists:

        for rank, result in enumerate(results, start=1):

            key = (
                result.get("source"),
                result.get("page"),
                result.get("chunk_id"),
                result.get("text")
            )

            fused_scores[key] = (
                fused_scores.get(key, 0)
                + 1 / (k + rank)
            )

            stored_results[key] = result

    ranked_keys = sorted(
        fused_scores,
        key=lambda key: fused_scores[key],
        reverse=True
    )

    final_results = []

    for key in ranked_keys:

        result = stored_results[key].copy()

        result["score"] = fused_scores[key]
        result["search_method"] = "hybrid"

        final_results.append(result)

    return final_results


class HybridRetriever:

    def __init__(self, vector_store, bm25_retriever):

        self.vector_store = vector_store
        self.bm25_retriever = bm25_retriever

    def search(
        self,
        query,
        query_embedding,
        top_k=5,
        candidate_k=20
    ):

        vector_results = self.vector_store.search(
            query_embedding,
            top_k=candidate_k
        )

        bm25_results = self.bm25_retriever.search(
            query,
            top_k=candidate_k
        )

        combined_results = reciprocal_rank_fusion(
            [vector_results, bm25_results]
        )

        return combined_results[:top_k]