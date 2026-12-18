import math
from typing import List, Tuple

def dot_product(v1: List[float], v2: List[float]) -> float:
    """Calculates the dot product of two vectors."""
    return sum(x * y for x, y in zip(v1, v2))

def magnitude(v: List[float]) -> float:
    """Calculates the Euclidean norm of a vector."""
    return math.sqrt(sum(x * x for x in v))

def cosine_similarity(v1: List[float], v2: List[float]) -> float:
    """Calculates cosine similarity between two vectors."""
    mag1, mag2 = magnitude(v1), magnitude(v2)
    if mag1 == 0 or mag2 == 0: return 0.0
    return dot_product(v1, v2) / (mag1 * mag2)

def retrieve_top_k(query: List[float], docs: List[Tuple[str, List[float]]], k: int) -> List[Tuple[str, float]]:
    """Retrieves top K documents based on cosine similarity."""
    scores = [(doc_id, cosine_similarity(query, vec)) for doc_id, vec in docs]
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[:k]

if __name__ == '__main__':
    database = [("doc1", [1.0, 0.0]), ("doc2", [0.0, 1.0]), ("doc3", [1.0, 1.0])]
    query_vec = [1.0, 0.1]
    results = retrieve_top_k(query_vec, database, 2)
    assert results[0][0] == "doc1"
    assert len(results) == 2
    assert results[1][1] > 0.6
    print("Retriever assertions passed successfully.")
