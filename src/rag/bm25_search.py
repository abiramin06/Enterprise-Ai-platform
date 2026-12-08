from rank_bm25 import BM25Okapi


class BM25Search:

    def __init__(self, documents):
        self.documents = documents

        tokenized_documents = [
            document["text"].lower().split()
            for document in documents
        ]

        self.bm25 = BM25Okapi(tokenized_documents)

    def search(self, query, limit=5):
        query_tokens = query.lower().split()

        scores = self.bm25.get_scores(query_tokens)

        ranked_indices = sorted(
            range(len(scores)),
            key=lambda index: scores[index],
            reverse=True
        )

        results = []

        for index in ranked_indices[:limit]:
            if scores[index] <= 0:
                continue

            results.append({
                "text": self.documents[index]["text"],
                "metadata": self.documents[index]["metadata"],
                "score": float(scores[index])
            })

        return results