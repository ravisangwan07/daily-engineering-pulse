import math
from typing import List, Tuple

class VectorRetriever:
    """Pure Python Cosine Similarity Top-K Vector Retriever for RAG pipelines."""

    def __init__(self, documents: List[str], embeddings: List[List[float]]):
        if len(documents) != len(embeddings):
            raise ValueError("Documents and embeddings must have the same length.")
        self.documents = documents
        self.embeddings = [self._normalize(emb) for emb in embeddings]

    @staticmethod
    def _dot_product(v1: List[float], v2: List[float]) -> float:
        return sum(a * b for a, b in zip(v1, v2))

    @staticmethod
    def _norm(v: List[float]) -> float:
        return math.sqrt(sum(a * a for a in v))

    @classmethod
    def _normalize(cls, v: List[float]) -> List[float]:
        mag = cls._norm(v)
        if mag == 0.0:
            return [0.0 for _ in v]
        return [a / mag for a in v]

    def retrieve(self, query_embedding: List[float], k: int = 3) -> List[Tuple[str, float]]:
        """Retrieve top-k documents most similar to the query embedding."""
        if not self.embeddings:
            return []

        norm_query = self._normalize(query_embedding)
        scores = []
        for doc, emb in zip(self.documents, self.embeddings):
            score = self._dot_product(norm_query, emb)
            scores.append((doc, score))

        scores.sort(key=lambda x: x[1], reverse=True)
        return scores[:k]

if __name__ == '__main__':
    docs = [
        "Python is a high-level programming language.",
        "Machine learning models require data and compute.",
        "Retrieval-Augmented Generation enhances LLM responses."
    ]
    embs = [
        [1.0, 0.1, 0.0],
        [0.1, 1.0, 0.2],
        [0.9, 0.2, 0.1]
    ]

    retriever = VectorRetriever(docs, embs)

    # Test 1: Retrieve top 2 matches for a query close to document 0 and 2
    query = [0.95, 0.15, 0.05]
    results = retriever.retrieve(query, k=2)
    assert len(results) == 2
    assert results[0][0] == "Python is a high-level programming language."

    # Test 2: Ensure order is strictly descending by score
    assert results[0][1] >= results[1][1]

    # Test 3: Request k greater than total documents
    all_results = retriever.retrieve(query, k=5)
    assert len(all_results) == 3

    print("All VectorRetriever assertions passed successfully!")
