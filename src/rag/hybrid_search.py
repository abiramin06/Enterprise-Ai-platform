def reciprocal_rank_fusion(vector_results, bm25_results, limit=5, k=60):
    combined = {}

    search_results = [
        vector_results,
        bm25_results
    ]

    for results in search_results:
        for rank, result in enumerate(results, start=1):

            metadata = result["metadata"]
            document_id = (
                metadata["source"],
                metadata["chunk_index"]
            )

            if document_id not in combined:
                combined[document_id] = {
                    "text": result["text"],
                    "metadata": metadata,
                    "hybrid_score": 0.0
                }

            combined[document_id]["hybrid_score"] += 1 / (k + rank)

    ranked_results = sorted(
        combined.values(),
        key=lambda item: item["hybrid_score"],
        reverse=True
    )

    return ranked_results[:limit]