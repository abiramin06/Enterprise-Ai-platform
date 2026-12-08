from src.rag.document_loader import DocumentLoader
from src.rag.embedding_service import EmbeddingService
from src.rag.vector_store import VectorStore
from src.rag.bm25_search import BM25Search
from src.rag.hybrid_search import reciprocal_rank_fusion


def test_hybrid_search():
    query = "employee attendance policy"

    # Load documents for BM25
    loader = DocumentLoader()
    documents = loader.load_documents(
        "data/raw/documents/corpus"
    )

    # Semantic search
    embedding_service = EmbeddingService()
    vector_store = VectorStore()

    query_embedding = embedding_service.generate_embeddings(
        [query]
    )[0]

    vector_results = vector_store.search(
        query_embedding,
        limit=5
    )

    # Keyword search
    bm25 = BM25Search(documents)
    bm25_results = bm25.search(query, limit=5)

    # Combine rankings
    results = reciprocal_rank_fusion(
        vector_results,
        bm25_results,
        limit=5
    )

    print("\nHybrid Search Results:")

    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Source:", result["metadata"]["source"])
        print("Hybrid Score:", round(result["hybrid_score"], 4))
        print("Text:", result["text"][:200])


if __name__ == "__main__":
    test_hybrid_search()