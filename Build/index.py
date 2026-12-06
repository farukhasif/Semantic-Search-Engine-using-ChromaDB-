import sys
from pathlib import Path

# Add project root to Python path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.search_engine import SemanticSearchEngine


DOCUMENT = """
Python is a popular programming language used in data science and AI.

Machine learning is a branch of artificial intelligence where
computers learn patterns from data.

Neural networks contain connected layers of artificial neurons.
Deep learning uses these layers to learn complex patterns.

Vector databases store embeddings and support similarity search.
ChromaDB is an open-source vector database.

Embeddings convert text into numerical vectors.
Sentence Transformers generates text embeddings.

Google Colab is a cloud notebook service for Python and machine learning.

Climate change refers to long-term changes in global temperatures.

Solar energy is renewable energy obtained from sunlight.

Cricket is a popular bat and ball sport in Pakistan.

A healthy diet includes fruits, vegetables and whole grains.
"""


def main():
    engine = SemanticSearchEngine(
        db_path=str(ROOT / "chroma_db")
    )

    total = engine.build_index(DOCUMENT)

    print(f"Index created successfully!")
    print(f"Total chunks stored: {total}")


if __name__ == "__main__":
    main()
