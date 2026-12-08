from src.rag.rag_assistant import RAGAssistant


def test_rag_assistant():
    assistant = RAGAssistant()

    question = "What is the employee leave policy?"

    answer = assistant.ask(question)

    print("\nQuestion:", question)
    print("\nRAG Answer:")
    print(answer)


if __name__ == "__main__":
    test_rag_assistant()