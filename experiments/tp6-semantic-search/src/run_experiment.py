import csv
import json
import sys
import time
from pathlib import Path
from statistics import mean

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"
RESULTS_DIR = BASE_DIR / "results"

sys.path.insert(0, str(Path(__file__).resolve().parent))

from baseline import TfidfSearch
from semantic_search import SemanticSearch
from evaluation import precision_at_k, recall_at_k, reciprocal_rank


TOP_K = 3
REPETITIONS = 5


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def evaluate_method(name, engine, queries):
    rows = []

    # Warm-up is excluded from latency measurements.
    engine.search(queries[0]["query"], top_k=TOP_K)

    for item in queries:
        query = item["query"]
        relevant_ids = item["relevant_doc_ids"]

        timings = []
        results = None

        for _ in range(REPETITIONS):
            start = time.perf_counter()
            results = engine.search(query, top_k=TOP_K)
            elapsed_ms = (time.perf_counter() - start) * 1000
            timings.append(elapsed_ms)

        ranked_ids = [result["id"] for result in results]

        rows.append({
            "method": name,
            "query_id": item["query_id"],
            "precision_at_3": precision_at_k(
                ranked_ids, relevant_ids, TOP_K
            ),
            "recall_at_3": recall_at_k(
                ranked_ids, relevant_ids, TOP_K
            ),
            "reciprocal_rank": reciprocal_rank(
                ranked_ids, relevant_ids
            ),
            "latency_ms": mean(timings),
            "top_3": ranked_ids
        })

    summary = {
        "method": name,
        "precision_at_3": mean(row["precision_at_3"] for row in rows),
        "recall_at_3": mean(row["recall_at_3"] for row in rows),
        "mrr": mean(row["reciprocal_rank"] for row in rows),
        "average_latency_ms": mean(row["latency_ms"] for row in rows)
    }

    return summary, rows


def main():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    documents = load_json(DATASET_DIR / "documents.json")
    queries = load_json(DATASET_DIR / "test_queries.json")

    print("Loading TF-IDF baseline...")
    start = time.perf_counter()
    tfidf = TfidfSearch(documents)
    tfidf_setup_ms = (time.perf_counter() - start) * 1000

    print("Loading multilingual E5 model...")
    start = time.perf_counter()
    semantic = SemanticSearch(documents)
    semantic_setup_ms = (time.perf_counter() - start) * 1000

    tfidf_summary, tfidf_rows = evaluate_method(
        "TF-IDF", tfidf, queries
    )

    semantic_summary, semantic_rows = evaluate_method(
        "Multilingual-E5-Small", semantic, queries
    )

    summaries = [tfidf_summary, semantic_summary]
    all_rows = tfidf_rows + semantic_rows

    print("\n=== EXPERIMENT RESULTS ===")

    print(f"Documents: {len(documents)}")
    print(f"Queries: {len(queries)}")
    print(f"Top K: {TOP_K}")
    print(f"Repetitions per query: {REPETITIONS}")

    print(f"\nTF-IDF setup time: {tfidf_setup_ms:.2f} ms")
    print(f"Semantic setup time: {semantic_setup_ms:.2f} ms")

    for summary in summaries:
        print(f"\n--- {summary['method']} ---")
        print(f"Precision@3: {summary['precision_at_3']:.4f}")
        print(f"Recall@3: {summary['recall_at_3']:.4f}")
        print(f"MRR: {summary['mrr']:.4f}")
        print(
            f"Average query latency: "
            f"{summary['average_latency_ms']:.2f} ms"
        )

    with (RESULTS_DIR / "summary.json").open(
        "w", encoding="utf-8"
    ) as file:
        json.dump({
            "configuration": {
                "document_count": len(documents),
                "query_count": len(queries),
                "top_k": TOP_K,
                "repetitions": REPETITIONS,
                "warmup_queries": 1
            },
            "setup_time_ms": {
                "tfidf": tfidf_setup_ms,
                "semantic": semantic_setup_ms
            },
            "results": summaries
        }, file, ensure_ascii=False, indent=2)

    with (RESULTS_DIR / "per_query_results.csv").open(
        "w", newline="", encoding="utf-8-sig"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "method",
                "query_id",
                "precision_at_3",
                "recall_at_3",
                "reciprocal_rank",
                "latency_ms",
                "top_3"
            ]
        )
        writer.writeheader()

        for row in all_rows:
            output = row.copy()
            output["top_3"] = " | ".join(output["top_3"])
            writer.writerow(output)

    print("\nResults saved:")
    print(RESULTS_DIR / "summary.json")
    print(RESULTS_DIR / "per_query_results.csv")


if __name__ == "__main__":
    main()
