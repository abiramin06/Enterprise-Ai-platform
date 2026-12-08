from openai import OpenAI
from config.settings import settings


class RAGAnswerGenerator:

    def __init__(self):
        if not settings.OPENROUTER_API_KEY:
            raise ValueError("OPENROUTER_API_KEY key is not configured.")

        self.client = OpenAI(
            api_key=settings.OPENROUTER_API_KEY,
            base_url="https://openrouter.ai/api/v1"
        )

        self.model = "openai/gpt-4o-mini"

    def _build_prompt(self, question, retrieved_documents):
        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        context_parts = []

        for document in retrieved_documents:
            metadata = document["metadata"]
            source = metadata["source"]
            content = document["text"]

            if "page" in metadata:
                citation = f"[Source: {source}, Page {metadata['page']}]"
            else:
                citation = f"[Source: {source}]"

            context_parts.append(f"{citation}\n{content}")

        context = "\n\n".join(context_parts)

        prompt = f"""
You are an enterprise knowledge assistant.

Answer the user's question using only the information
in the provided context.

CITATION RULES:
1. Every factual statement must include a citation.
2. Copy the complete citation label exactly as provided.
3. TXT, DOCX and CSV citations must use [Source: filename].
4. PDF citations must use [Source: filename, Page X].
5. Never shorten, modify or invent citations.
6. If the context does not contain the answer, respond exactly:
I don't have information on that.

Context:
{context}

Question:
{question}

Answer:
"""
        return prompt

    def generate_answer(self, question, retrieved_documents):
        if not retrieved_documents:
            return "I don't have information on that."

        prompt = self._build_prompt(question, retrieved_documents)

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.2
            )

            answer = response.choices[0].message.content

            if not answer:
                raise ValueError("The model returned an empty response.")

            return answer.strip()

        except Exception as error:
            raise RuntimeError(
                f"RAG answer generation failed: {error}"
            ) from error

    def generate_answer_stream(self, question, retrieved_documents):
        if not retrieved_documents:
            yield "I don't have information on that."
            return

        prompt = self._build_prompt(question, retrieved_documents)

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.2,
                stream=True
            )

            for chunk in response:
                content = chunk.choices[0].delta.content

                if content:
                    yield content

        except Exception as error:
            raise RuntimeError(
                f"RAG streaming failed: {error}"
            ) from error