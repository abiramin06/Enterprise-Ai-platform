from src.rag.retrieval_pipeline import RetrievalPipeline
from src.rag.answer_generator import RAGAnswerGenerator


class RAGAssistant:

    def __init__(self):
        self.retrieval = RetrievalPipeline()
        self.answer_generator = RAGAnswerGenerator()

    def ask(self, question):
        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        try:
            retrieved_documents = self.retrieval.search(question, limit=5)

            if not retrieved_documents:
                return "I don't have information on that."

            answer = self.answer_generator.generate_answer(
                question,
                retrieved_documents
            )
            return answer
        finally:
            self.retrieval.close()
                    
    def ask_stream(self, question):
        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        try:
            retrieved_documents = self.retrieval.search(
                question,
                limit=5
            )

            if not retrieved_documents:
                yield "I don't have information on that."
                return

            yield from self.answer_generator.generate_answer_stream(
                question,
                retrieved_documents
            )

        finally:
            self.retrieval.close()
        