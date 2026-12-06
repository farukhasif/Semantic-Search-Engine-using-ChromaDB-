import time
import numpy as np

from src.search_engine import SemanticSearchEngine


QUERIES = [
    "How do computers learn from data?",
    "Which language is used in data science?",
    "What are neural networks?",
    "What is a vector database?",
    "How are text embeddings created?",
    "What is Google Colab?",
    "Why is the earth getting warmer?",
    "How does solar energy work?",
    "Which sport is popular in Pakistan?",
    "How can I stay healthy?"
]


def main():
    engine = SemanticSearchEngine(
        db_path="./chroma_db"
    )

    engine.load_index()

    collection = engine.collection

    data = collection.get(
        include=["embeddings", "documents"]
    )

    all_embeddings = np.asarray(data["embeddings"])

    latencies = []

    print("\nSEMANTIC SEARCH BENCHMARK")
    print("-" * 50)

    for number, query in enumerate(QUERIES, 1):

        start = time.perf_counter()

        results = engine.search(query, k=3)

        latency = (time.perf_counter() - start) * 1000
        latencies.append(latency)

        print(f"\nQuery {number}: {query}")
        print(f"Latency: {latency:.2f} ms")

        if results:
            print("Top result:")
            print(results[0]["document"][:100])

    if latencies:
        print("\n--- BENCHMARK SUMMARY ---")
        print(f"Average latency: {np.mean(latencies):.2f} ms")
        print(f"Minimum latency: {np.min(latencies):.2f} ms")
        print(f"Maximum latency: {np.max(latencies):.2f} ms")
        print(
            f"P95 latency: {np.percentile(latencies, 95):.2f} ms"
        )
        print(f"Total documents: {len(all_embeddings)}")


if __name__ == "__main__":
    main()
