import hashlib
from typing import List, Optional


class MerkleTree:
    def __init__(self, leaves: List[str]):
        self.leaves = [self._hash(x) for x in leaves]
        self.root = self._build_tree(self.leaves)

    def _hash(self, data: str) -> str:
        return hashlib.sha256(data.encode("utf-8")).hexdigest()

    def _build_tree(self, nodes: List[str]) -> Optional[str]:
        if not nodes:
            return None
        while len(nodes) > 1:
            if len(nodes) % 2 != 0:
                nodes.append(nodes[-1])  # дублируем последний элемент
            nodes = [
                self._hash(nodes[i] + nodes[i + 1])
                for i in range(0, len(nodes), 2)
            ]
        return nodes[0]

    def get_root(self) -> Optional[str]:
        return self.root
