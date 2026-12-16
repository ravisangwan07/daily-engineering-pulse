from typing import Dict, Hashable, TypeVar

T = TypeVar("T", bound=Hashable)


class DisjointSetUnion:
    """A Disjoint Set Union (Union-Find) data structure with path compression and union by rank."""

    def __init__(self) -> None:
        self.parent: Dict[Hashable, Hashable] = {}
        self.rank: Dict[Hashable, int] = {}

    def make_set(self, x: Hashable) -> None:
        """Create a new set consisting of the single element x."""
        if x not in self.parent:
            self.parent[x] = x
            self.rank[x] = 0

    def find(self, x: Hashable) -> Hashable:
        """Find the representative of the set containing x with path compression."""
        if x not in self.parent:
            raise KeyError(f"{x} is not in the DSU data structure.")
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: Hashable, y: Hashable) -> bool:
        """Merge the sets containing x and y. Returns True if a merge occurred, False if already connected."""
        self.make_set(x)
        self.make_set(y)

        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False

        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1

        return True


if __name__ == "__main__":
    dsu = DisjointSetUnion()
    dsu.union(1, 2)
    dsu.union(2, 3)
    dsu.union(4, 5)

    assert dsu.find(1) == dsu.find(3)
    assert dsu.find(4) == dsu.find(5)
    assert dsu.find(1) != dsu.find(4)

    print("All DSU assertions passed successfully!")
