from src.rag.document_loader import DocumentLoader
from src.rag.bm25_search import BM25Search


def test_bm25():
    loader = DocumentLoader()

    documents = loader.load_documents(
        "data/raw/documents/corpus"
    )

    bm25 = BM25Search(documents)

    query = "employee attendance policy"
    results = bm25.search(query, limit=3)

    print("\nQuestion:", query)
    print("\nBM25 Search Results:")

    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Source:", result["metadata"]["source"])
        print("Score:", round(result["score"], 4))
        print("Text:", result["text"][:200])


if __name__ == "__main__":
    test_bm25()