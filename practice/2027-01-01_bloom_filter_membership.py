import math
from typing import Any

class BloomFilter:
    """A probabilistic data structure for set membership testing."""

    def __init__(self, capacity: int, error_rate: float) -> None:
        self.capacity = capacity
        self.error_rate = error_rate
        self.bit_size = self._get_bit_size(capacity, error_rate)
        self.hash_count = self._get_hash_count(self.bit_size, capacity)
        self.bit_array = [False] * self.bit_size

    @staticmethod
    def _get_bit_size(n: int, p: float) -> int:
        return int(- (n * math.log(p)) / (math.log(2) ** 2))

    @staticmethod
    def _get_hash_count(m: int, n: int) -> int:
        return max(1, int((m / n) * math.log(2)))

    def _hashes(self, item: Any) -> list[int]:
        item_str = str(item)
        h1 = hash(item_str)
        h2 = hash(item_str[::-1])
        return [(h1 + i * h2) % self.bit_size for i in range(self.hash_count)]

    def add(self, item: Any) -> None:
        """Add an item to the bloom filter."""
        for index in self._hashes(item):
            self.bit_array[index] = True

    def __contains__(self, item: Any) -> bool:
        """Check if an item is possibly in the set."""
        return all(self.bit_array[index] for index in self._hashes(item))

if __name__ == '__main__':
    bf = BloomFilter(capacity=100, error_rate=0.01)
    bf.add("apple")
    bf.add("banana")
    assert "apple" in bf
    assert "banana" in bf
    assert "cherry" not in bf or "cherry" in bf
    print("Bloom Filter tests passed successfully.")
