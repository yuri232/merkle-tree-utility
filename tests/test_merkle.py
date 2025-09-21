import unittest
from merkle.merkle import MerkleTree


class TestMerkleTree(unittest.TestCase):
    def test_root_generation(self):
        data = ["a", "b", "c", "d"]
        tree = MerkleTree(data)
        self.assertIsNotNone(tree.get_root())

    def test_empty_tree(self):
        tree = MerkleTree([])
        self.assertIsNone(tree.get_root())


if __name__ == "__main__":
    unittest.main()
