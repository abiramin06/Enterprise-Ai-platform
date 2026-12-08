from src.rag.query_rewriter import QueryRewriter


def test_query_rewriter():
    rewriter = QueryRewriter()

    test_queries = [
        "How many leaves can employees take?",
        "What are the attendance rules?",
        "Explain the complaint process",
        "What are the salary details?"
    ]

    for query in test_queries:
        rewritten = rewriter.rewrite(query)

        print("\nOriginal:", query)
        print("Rewritten:", rewritten)


if __name__ == "__main__":
    test_query_rewriter()