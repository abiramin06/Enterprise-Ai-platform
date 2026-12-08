from src.rag.hyde import HyDE
from src.rag.embedding_service import EmbeddingService
from src.rag.vector_store import VectorStore


def test_hyde():
    query = "How many leaves can employees take?"

    # Generate hypothetical document
    hyde = HyDE()
    hypothetical_document = hyde.generate_hypothetical_document(query)

    print("Original Query:", query)
    print("\nHypothetical Document:")
    print(hypothetical_document)

    # Convert hypothetical document into embedding
    embedding_service = EmbeddingService()

    embedding = embedding_service.generate_embeddings(
        [hypothetical_document]
    )[0]

    # Search Qdrant
    vector_store = VectorStore()
    results = vector_store.search(embedding, limit=3)

    print("\nHyDE Search Results:")

    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Source:", result["metadata"]["source"])
        print("Score:", round(result["score"], 4))
        print("Text:", result["text"][:200])


if __name__ == "__main__":
    test_hyde()