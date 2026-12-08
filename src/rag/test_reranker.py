from src.rag.document_loader import DocumentLoader
from src.rag.embedding_service import EmbeddingService
from src.rag.vector_store import VectorStore
from src.rag.reranker import DocumentReranker


def test_reranker():
    query = "How many leaves can employees take?"

    # Retrieve initial results from Qdrant
    embedding_service = EmbeddingService()
    vector_store = VectorStore()

    query_embedding = embedding_service.generate_embeddings(
        [query]
    )[0]

    initial_results = vector_store.search(
        query_embedding,
        limit=10
    )

    print("\nInitial Search Results:")

    for result in initial_results[:3]:
        print(result["metadata"]["source"], result["score"])

    # Rerank retrieved documents
    reranker = DocumentReranker()

    reranked_results = reranker.rerank(
        query,
        initial_results,
        limit=5
    )

    print("\nReranked Results:")

    for index, result in enumerate(reranked_results, start=1):
        print(f"\nResult {index}")
        print("Source:", result["metadata"]["source"])
        print("Rerank Score:", round(result["rerank_score"], 4))
        print("Text:", result["text"][:200])


if __name__ == "__main__":
    test_reranker()