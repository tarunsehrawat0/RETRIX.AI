"""Pipeline selection utilities."""
def select_best_pipeline(
    benchmark_results,
    quality_weight=0.70,
    speed_weight=0.20,
    cost_weight=0.10
):
    """
    Select the best pipeline from measured benchmark results.

    Expected input:

    [
        {
            "name": "Simple RAG",
            "quality": 0.75,
            "latency": 1.5,
            "cost": 0.002
        }
    ]
    """

    if not benchmark_results:
        raise ValueError("No benchmark results provided")

    if min(quality_weight, speed_weight, cost_weight) < 0:
        raise ValueError("Weights cannot be negative")

    total_weight = (
        quality_weight + speed_weight + cost_weight
    )

    if total_weight <= 0:
        raise ValueError("At least one weight must be positive")

    quality_weight /= total_weight
    speed_weight /= total_weight
    cost_weight /= total_weight

    for result in benchmark_results:

        if not 0 <= result["quality"] <= 1:
            raise ValueError("Quality must be between 0 and 1")

        if result["latency"] < 0 or result["cost"] < 0:
            raise ValueError("Latency and cost cannot be negative")

    max_latency = max(
        result["latency"] for result in benchmark_results
    )

    max_cost = max(
        result["cost"] for result in benchmark_results
    )

    scored_results = []

    for result in benchmark_results:

        # Normalize speed and cost.
        speed_score = (
            1 - result["latency"] / max_latency
            if max_latency > 0 else 1
        )

        cost_score = (
            1 - result["cost"] / max_cost
            if max_cost > 0 else 1
        )

        quality_score = result["quality"]

        final_score = (
            quality_weight * quality_score
            + speed_weight * speed_score
            + cost_weight * cost_score
        )

        scored_results.append({
            **result,
            "speed_score": speed_score,
            "cost_score": cost_score,
            "final_score": final_score
        })

    scored_results.sort(
        key=lambda item: item["final_score"],
        reverse=True
    )

    return {
        "best_pipeline": scored_results[0]["name"],
        "best_score": scored_results[0]["final_score"],
        "all_results": scored_results
    }