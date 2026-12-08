from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from uuid import uuid4


class VectorStore:

    def __init__(self, collection_name="enterprise_documents_v2"):
        self.client = QdrantClient(path="data/qdrant")
        self.collection_name = collection_name

        collections = self.client.get_collections().collections
        existing_names = [collection.name for collection in collections]

        if self.collection_name not in existing_names:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=384,
                    distance=Distance.COSINE
                )
            )

    def add_documents(self, documents, embeddings):
        if len(documents) != len(embeddings):
            raise ValueError("Documents and embeddings count must match.")

        points = []

        for document, embedding in zip(documents, embeddings):
            points.append(
                PointStruct(
                    id=str(uuid4()),
                    vector=embedding,
                    payload={
                        "text": document["text"],
                        **document["metadata"]
                    }
                )
            )

        if points:
            self.client.upsert(
                collection_name=self.collection_name,
                points=points
            )

        return len(points)

    def search(self, query_embedding, limit=5):
        results = self.client.query_points(
            collection_name=self.collection_name,
            query=query_embedding,
            limit=limit,
            with_payload=True
        ).points

        return [
            {
                "text": result.payload["text"],
                "metadata": {
                    key: value
                    for key, value in result.payload.items()
                    if key != "text"
                },
                "score": result.score
            }
            for result in results
        ]