"""Evaluation metrics."""

"""Evaluation metrics for RETRIX AI."""

def precision_at_k(retrieved, relevant, k=5):
    """Calculate Precision@K."""

    if k <= 0:
        raise ValueError("k must be greater than zero")

    retrieved_k = retrieved[:k]

    if not retrieved_k:
        return 0.0

    relevant_set = set(relevant)
    hits = sum(1 for item in retrieved_k if item in relevant_set)

    return hits / len(retrieved_k)


def recall_at_k(retrieved, relevant, k=5):
    """Calculate Recall@K."""

    if k <= 0:
        raise ValueError("k must be greater than zero")

    relevant_set = set(relevant)

    if not relevant_set:
        return 0.0

    retrieved_k = retrieved[:k]
    hits = sum(1 for item in retrieved_k if item in relevant_set)

    return hits / len(relevant_set)


def reciprocal_rank(retrieved, relevant):
    """Calculate Reciprocal Rank for one query."""

    relevant_set = set(relevant)

    for rank, item in enumerate(retrieved, start=1):
        if item in relevant_set:
            return 1.0 / rank

    return 0.0


def mean_reciprocal_rank(all_retrieved, all_relevant):
    """Calculate Mean Reciprocal Rank across queries."""

    if not all_retrieved:
        return 0.0

    if len(all_retrieved) != len(all_relevant):
        raise ValueError("Query and relevance lists must match")

    scores = [
        reciprocal_rank(retrieved, relevant)
        for retrieved, relevant in zip(all_retrieved, all_relevant)
    ]

    return sum(scores) / len(scores)


def f1_at_k(retrieved, relevant, k=5):
    """Calculate F1 score at K."""

    precision = precision_at_k(retrieved, relevant, k)
    recall = recall_at_k(retrieved, relevant, k)

    if precision + recall == 0:
        return 0.0

    return 2 * precision * recall / (precision + recall)


def evaluate_retrieval(retrieved, relevant, k=5):
    """Calculate all retrieval metrics for one query."""

    return {
        "precision_at_k": precision_at_k(retrieved, relevant, k),
        "recall_at_k": recall_at_k(retrieved, relevant, k),
        "mrr": reciprocal_rank(retrieved, relevant),
        "f1_at_k": f1_at_k(retrieved, relevant, k)
    }