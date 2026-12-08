from src.rag.retrieval_pipeline import RetrievalPipeline


def test_retrieval_pipeline():
    pipeline = RetrievalPipeline()

    query = "How many leaves can employees take?"

    results = pipeline.search(query, limit=5)

    print("\nUser Question:", query)
    print("\nFinal Retrieved Documents:")

    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Source:", result["metadata"]["source"])
        print("Score:", round(result["rerank_score"], 4))
        print("Content:", result["text"][:250])



if __name__ == "__main__":
    test_retrieval_pipeline()