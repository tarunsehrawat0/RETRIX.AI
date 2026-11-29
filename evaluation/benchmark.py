"""Benchmark utilities."""

"""Benchmark different retrieval methods in RETRIX AI."""

import time

from evaluation.metrics import evaluate_retrieval


def benchmark_retrievers(
    retrievers,
    evaluation_data,
    k=5,
    id_key="chunk_id"
):
    """
    Compare multiple retrieval methods.

    retrievers:
        Dictionary containing method names and search functions.

    evaluation_data:
        List of dictionaries containing:
        {
            "query": "What is machine learning?",
            "relevant_ids": [1, 2]
        }

    Each search function must accept:
        search_function(query, top_k)

    Each result must contain the id_key field.
    """

    if not evaluation_data:
        raise ValueError("Evaluation dataset cannot be empty")

    if not retrievers:
        raise ValueError("No retrievers provided")

    benchmark_results = {}

    for method_name, search_function in retrievers.items():

        print(f"\nBenchmarking: {method_name}")

        all_retrieved = []
        all_relevant = []
        execution_times = []

        for example in evaluation_data:

            query = example["query"]
            relevant_ids = example["relevant_ids"]

            start_time = time.perf_counter()

            results = search_function(query, k)

            elapsed = time.perf_counter() - start_time

            execution_times.append(elapsed)

            retrieved_ids = [
                result[id_key]
                for result in results
                if id_key in result
            ]

            all_retrieved.append(retrieved_ids)
            all_relevant.append(relevant_ids)

        # Calculate metrics across all evaluation questions
        query_metrics = [
            evaluate_retrieval(retrieved, relevant, k)
            for retrieved, relevant in zip(
                all_retrieved, all_relevant
            )
        ]

        total_queries = len(query_metrics)

        average_metrics = {
            metric: sum(
                result[metric] for result in query_metrics
            ) / total_queries
            for metric in query_metrics[0]
        }

        average_time = sum(execution_times) / len(execution_times)

        benchmark_results[method_name] = {
            **average_metrics,
            "average_time_seconds": average_time,
            "total_queries": total_queries
        }

        print("Precision@K:", round(
            average_metrics["precision_at_k"], 4
        ))
        print("Recall@K:", round(
            average_metrics["recall_at_k"], 4
        ))
        print("MRR:", round(
            average_metrics["mrr"], 4
        ))
        print("F1@K:", round(
            average_metrics["f1_at_k"], 4
        ))
        print("Average time:", round(average_time, 4), "seconds")

    return benchmark_results


def display_benchmark_results(results):
    """Print a comparison table of benchmark results."""

    print("\n" + "=" * 90)
    print("              RETRIX AI - RAG BENCHMARK RESULTS")
    print("=" * 90)

    print(
        f"{'Method':<25}"
        f"{'Precision':<13}"
        f"{'Recall':<13}"
        f"{'MRR':<10}"
        f"{'F1':<10}"
        f"{'Time (s)':<12}"
    )

    print("-" * 90)

    for method, metrics in results.items():

        print(
            f"{method:<25}"
            f"{metrics['precision_at_k']:<13.4f}"
            f"{metrics['recall_at_k']:<13.4f}"
            f"{metrics['mrr']:<10.4f}"
            f"{metrics['f1_at_k']:<10.4f}"
            f"{metrics['average_time_seconds']:<12.4f}"
        )

    print("=" * 90)