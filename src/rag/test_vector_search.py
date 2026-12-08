from src.rag.embedding_service import EmbeddingService
from src.rag.vector_store import VectorStore


def test_search():
    embedding_service = EmbeddingService()
    vector_store = VectorStore()

    question = "What is the company attendance policy?"

    query_embedding = embedding_service.generate_embeddings(
        [question]
    )[0]

    results = vector_store.search(query_embedding, limit=3)

    print("\nQuestion:", question)
    print("\nSearch Results:")

    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Source:", result["metadata"]["source"])
        print("Score:", round(result["score"], 4))
        print("Text:", result["text"][:200])


if __name__ == "__main__":
    test_search()