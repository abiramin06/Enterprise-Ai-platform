from src.rag.document_loader import DocumentLoader
from src.rag.embedding_service import EmbeddingService
from src.rag.vector_store import VectorStore


def index_documents():
    loader = DocumentLoader()

    corpus_documents = loader.load_documents(
        "data/raw/documents/corpus"
    )

    hr_policy_documents = loader.load_documents(
        "data/raw/documents"
    )

    hr_policy_documents = [
        document for document in hr_policy_documents
        if document["metadata"]["source"] == "company_hr_policy.txt"
    ]

    documents = corpus_documents + hr_policy_documents

    if not documents:
        print("No documents found.")
        return

    print("Corpus chunks:", len(corpus_documents))
    print("HR policy chunks:", len(hr_policy_documents))
    print("Total chunks:", len(documents))

    embedding_service = EmbeddingService()
    texts = [document["text"] for document in documents]
    embeddings = embedding_service.generate_embeddings(texts)

    vector_store = VectorStore()

    try:
        stored_count = vector_store.add_documents(
            documents,
            embeddings
        )

        print("Indexing completed successfully!")
        print("New vectors stored:", stored_count)

        collection_info = vector_store.client.get_collection(
            vector_store.collection_name
        )
        print("Total vectors:", collection_info.points_count)

    finally:
        vector_store.client.close()


if __name__ == "__main__":
    index_documents()