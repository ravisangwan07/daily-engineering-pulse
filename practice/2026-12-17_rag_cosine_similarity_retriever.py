import math
from typing import List, Tuple

class VectorRetriever:
    """Pure Python Cosine Similarity Top-K Vector Retriever for RAG pipelines."""

    def __init__(self, corpus_embeddings: List[List[float]], documents: List[str]):
        self.embeddings = corpus_embeddings
        self.documents = documents
        self._norms = [self._compute_norm(vec) for vec in self.embeddings]

    @staticmethod
    def _compute_norm(vec: List[float]) -> float:
        return math.sqrt(sum(v * v for v in vec))

    @staticmethod
    def _dot_product(v1: List[float], v2: List[float]) -> float:
        return sum(a * b for a, b in zip(v1, v2))

    def retrieve(self, query_embedding: List[float], k: int = 3) -> List[Tuple[str, float]]:
        """Retrieve top-k most similar documents using cosine similarity."""
        if not self.embeddings or not self.documents:
            return []

        q_norm = self._compute_norm(query_embedding)
        if q_norm == 0.0:
            return [(self.documents[i], 0.0) for i in range(min(k, len(self.documents)))]

        scores = []
        for idx, (doc, emb, norm) in enumerate(zip(self.documents, self.embeddings, self._norms)):
            if norm == 0.0:
                score = 0.0
            else:
                dot = self._dot_product(query_embedding, emb)
                score = dot / (q_norm * norm)
            scores.append((doc, score))

        scores.sort(key=lambda x: x[1], reverse=True)
        return scores[:k]


if __name__ == '__main__':
    corpus = [
        "The quick brown fox jumps over the lazy dog",
        "Artificial intelligence and machine learning",
        "Python is a versatile programming language"
    ]
    embeddings = [
        [1.0, 1.0, 0.0],
        [0.0, 1.0, 1.0],
        [1.0, 0.0, 1.0]
    ]
    
    retriever = VectorRetriever(embeddings, corpus)
    
    # Test 1: Exact match with first vector
    res1 = retriever.retrieve([1.0, 1.0, 0.0], k=1)
    assert res1[0][0] == "The quick brown fox jumps over the lazy dog"
    assert math.isclose(res1[0][1], 1.0, rel_tol=1e-5)

    # Test 2: Top-2 retrieval
    res2 = retriever.retrieve([1.0, 0.5, 0.5], k=2)
    assert len(res2) == 2

    # Test 3: Zero vector query handling
    res3 = retriever.retrieve([0.0, 0.0, 0.0], k=1)
    assert len(res3) == 1
    assert res3[0][1] == 0.0

    print("All vector retriever assertions passed successfully!")
