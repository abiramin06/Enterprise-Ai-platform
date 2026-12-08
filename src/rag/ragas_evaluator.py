import json
from pathlib import Path
import os
import asyncio
from openai import AsyncOpenAI
from ragas.llms import llm_factory
from ragas.embeddings import HuggingfaceEmbeddings
from ragas.metrics.collections import (
    Faithfulness,
    AnswerRelevancy,
    ContextPrecision,
    ContextRecall,
)

from config.settings import settings
from src.rag.retrieval_pipeline import RetrievalPipeline
from src.rag.answer_generator import RAGAnswerGenerator
from ragas.embeddings import BaseRagasEmbedding
from src.rag.embedding_service import EmbeddingService

class ProjectEmbeddings(BaseRagasEmbedding):

    def __init__(self):
        self.service = EmbeddingService()

    def embed_text(self, text):
        return self.service.generate_embeddings([text])[0]

    def embed_texts(self, texts):
        return self.service.generate_embeddings(texts)
    
    async def aembed_text(self, text):
        return self.embed_text(text)

    async def aembed_query(self, text):
        return self.embed_text(text)

    async def aembed_documents(self, texts):
        return self.embed_texts(texts)

class RAGASEvaluator:

    def __init__(self):
        if not settings.GEMINI_API_KEY:
            raise ValueError("Gemini API key is not configured.")
        
        client = AsyncOpenAI(
            api_key=settings.OPENROUTER_API_KEY,
            base_url="https://openrouter.ai/api/v1"
        )

        self.llm = llm_factory(
            model="openai/gpt-4o-mini",
            provider="openai",
            client=client,
            adapter="instructor",
        )

        print("RAGAS async status:", self.llm.is_async)

        self.embeddings = ProjectEmbeddings()
        

        self.metrics = {
            "faithfulness": Faithfulness(llm=self.llm),
            "answer_relevancy": AnswerRelevancy(
                llm=self.llm,
                embeddings=self.embeddings,
            ),
            "context_precision": ContextPrecision(llm=self.llm),
            "context_recall": ContextRecall(llm=self.llm),
        }

    async def evaluate_question(self, question, ground_truth):
        retrieval = RetrievalPipeline()

        try:
            documents = retrieval.search(question, limit=5)

            if not documents:
                answer = "I don't have information on that."
            else:
                answer = RAGAnswerGenerator().generate_answer(
                    question, documents
                )

            contexts = [doc["text"] for doc in documents]
            scores = {}

            for name, metric in self.metrics.items():
                if name == "faithfulness":
                    inputs = {
                        "user_input": question,
                        "response": answer,
                        "retrieved_contexts": contexts
                    }

                elif name == "answer_relevancy":
                    inputs = {
                        "user_input": question,
                        "response": answer
                    }

                else:
                    inputs = {
                        "user_input": question,
                        "reference": ground_truth,
                        "retrieved_contexts": contexts
                    }

                result = await metric.ascore(**inputs)
                scores[name] = result.value

            return {
                "question": question,
                "answer": answer,
                "ground_truth": ground_truth,
                "retrieved_contexts": contexts,
                "scores": scores
            }

        finally:
            retrieval.close()

    async def evaluate_dataset(self):
        dataset_path = Path("data/evaluation/golden_dataset.json")
        output_path = Path("reports/evaluations/ragas_evaluation.json")

        with dataset_path.open("r", encoding="utf-8-sig") as file:
            questions = json.load(file)

        results = []

        for index, item in enumerate(questions, start=1):
            print(f"Evaluating question {index}/{len(questions)}")

            result = await self.evaluate_question(
                item["question"],
                item["ground_truth"]
            )

            result["source"] = item["source"]
            results.append(result)

        output_path.parent.mkdir(parents=True, exist_ok=True)

        with output_path.open("w", encoding="utf-8") as file:
            json.dump(results, file, indent=4, ensure_ascii=False)

        print(f"\nEvaluation completed: {len(results)} questions")
        print(f"Results saved to: {output_path}")

        return results

if __name__ == "__main__":
    evaluator = RAGASEvaluator()
    asyncio.run(evaluator.evaluate_dataset())   