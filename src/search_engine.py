import chromadb
from sentence_transformers import SentenceTransformer
from pathlib import Path

from .chunking import recursive_split


class SemanticSearchEngine:

    def __init__(
        self,
        db_path="./chroma_db",
        model_name="all-MiniLM-L6-v2",
        collection_name="week2_docs"
    ):
        self.db_path = str(Path(db_path))
        self.model = SentenceTransformer(model_name)

        self.client = chromadb.PersistentClient(
            path=self.db_path
        )

        self.collection_name = collection_name
        self.collection = None

    def build_index(self, document, chunk_size=300):

        chunks = recursive_split(
            document,
            chunk_size=chunk_size
        )

        if not chunks:
            raise ValueError("Document is empty.")

        try:
            self.client.delete_collection(
                self.collection_name
            )
        except Exception:
            pass

        self.collection = self.client.create_collection(
            name=self.collection_name,
            metadata={"hnsw:space": "cosine"}
        )

        embeddings = self.model.encode(
            chunks,
            normalize_embeddings=True
        ).tolist()

        self.collection.add(
            ids=[f"chunk_{i}" for i in range(len(chunks))],
            documents=chunks,
            embeddings=embeddings,
            metadatas=[
                {
                    "chunk_index": i,
                    "length": len(chunk)
                }
                for i, chunk in enumerate(chunks)
            ]
        )

        return len(chunks)

    def load_index(self):

        self.collection = self.client.get_collection(
            self.collection_name
        )

        return self.collection.count()

    def search(self, query, k=3):

        if not query.strip():
            raise ValueError("Search query cannot be empty.")

        if k < 1:
            raise ValueError("k must be at least 1.")

        if self.collection is None:
            self.load_index()

        count = self.collection.count()

        if count == 0:
            return []

        query_embedding = self.model.encode(
            [query],
            normalize_embeddings=True
        ).tolist()

        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=min(k, count)
        )

        return [
            {
                "id": results["ids"][0][i],
                "document": results["documents"][0][i],
                "distance": results["distances"][0][i]
            }
            for i in range(len(results["ids"][0]))
        ]
