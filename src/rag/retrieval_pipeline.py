from src.rag.document_loader import DocumentLoader
from src.rag.embedding_service import EmbeddingService
from src.rag.vector_store import VectorStore
from src.rag.bm25_search import BM25Search
from src.rag.hybrid_search import reciprocal_rank_fusion
from src.rag.query_rewriter import QueryRewriter
from src.rag.hyde import HyDE
from src.rag.reranker import DocumentReranker


class RetrievalPipeline:

    def __init__(self):
        self.loader = DocumentLoader()
        self.documents = self.loader.load_documents(
            "data/raw/documents/corpus"
        )

        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()
        self.bm25 = BM25Search(self.documents)
        self.query_rewriter = QueryRewriter()
        self.hyde = HyDE()
        self.reranker = DocumentReranker()

    def search(self, query, limit=5):
        # Rewrite the question
        rewritten_query = self.query_rewriter.rewrite(query)

        # Generate hypothetical document
        hypothetical_document = (
            self.hyde.generate_hypothetical_document(
                rewritten_query
            )
        )

        # Generate query embedding
        query_embedding = self.embedding_service.generate_embeddings(
            [hypothetical_document]
        )[0]

        # Semantic search
        vector_results = self.vector_store.search(
            query_embedding,
            limit=10
        )

        # Keyword search
        bm25_results = self.bm25.search(
            rewritten_query,
            limit=10
        )

        # Combine results
        hybrid_results = reciprocal_rank_fusion(
            vector_results,
            bm25_results,
            limit=10
        )

        # Rerank results
        final_results = self.reranker.rerank(
            query,
            hybrid_results,
            limit=limit
        )

        return final_results
    def close(self):
        self.vector_store.client.close()